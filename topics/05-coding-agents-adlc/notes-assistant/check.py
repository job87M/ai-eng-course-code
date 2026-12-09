"""Check Lab 5: the repo you worked on with a coding agent.

    python check.py <path-to-your-notesbot-repo>
    python check.py solution        (builds the reference repo in a temp folder and checks that)
    python check.py starter         (the untouched starter: expected to fail)

Adapted from the course1 Topic 5 checker.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
STARTER = LAB / "starter"
failures: list[str] = []


def need(cond: bool, msg: str) -> bool:
    print(("[pass] " if cond else "[FAIL] ") + msg)
    if not cond:
        failures.append(msg)
    return cond


def run(cmd: list[str], cwd: Path, **kw):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, **kw)


def test_count(repo: Path) -> int:
    n = 0
    for f in (repo / "tests").glob("test_*.py") if (repo / "tests").exists() else []:
        n += len(re.findall(r"^\s*(?:async\s+)?def test_", f.read_text(encoding="utf-8"), re.M))
    return n


ACCEPTANCE = r'''
import json, subprocess, sys
res = {}
def check(name, fn):
    try:
        res[name] = bool(fn())
    except BaseException:
        res[name] = False
from notesbot.store import load_chunks, filter_chunks
from notesbot.answer import answer_question
C = load_chunks()
def bad():
    try:
        filter_chunks(C, "nope.md")
    except ValueError:
        return True
    return False
def never(q, c):
    raise AssertionError("model called")
def cli(*a):
    return subprocess.run([sys.executable, "-m", "notesbot", *a], capture_output=True, text=True)
check("filter_source", lambda: len(filter_chunks(C, "support.md")) == 3 and len(filter_chunks(C)) == 6)
check("filter_bad", bad)
check("source_used", lambda: answer_question("billing rotation changes", C, source="engineering.md")["sources"] == ["engineering.md"])
check("unknown", lambda: answer_question("zebra migration", C, never) == {"answer": "I don't know.", "sources": []})
check("threshold", lambda: answer_question("deleted accounts restored", C, never, min_score=99)["sources"] == [])
check("cli_source", lambda: (lambda r: r.returncode == 0 and "support.md" in r.stdout and "engineering.md" not in r.stdout)(cli("deleted accounts restored", "--source", "support.md")))
check("cli_bad", lambda: cli("refunds", "--source", "nope.md").returncode == 2)
print("RESULT" + json.dumps(res))
'''

ACCEPT_NAMES = {
    "filter_source": "filter_chunks keeps only the chosen source (and everything with no source)",
    "filter_bad": "an unknown source raises ValueError",
    "source_used": "answer_question(source=...) answers from that file only",
    "unknown": "nothing relevant gives \"I don't know.\" without calling the model",
    "threshold": "min_score is honoured",
    "cli_source": "the command line accepts --source",
    "cli_bad": "the command line exits 2 for an unknown source",
}


def hook_commands(repo: Path) -> list[str]:
    p = repo / ".claude" / "settings.json"
    if not p.exists():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except ValueError:
        return []
    cmds = []
    for groups in data.get("hooks", {}).values():
        for g in groups:
            for h in g.get("hooks", []):
                if h.get("type") == "command" and h.get("command"):
                    cmds.append(h["command"])
    return cmds


def gate_exit(repo: Path, cmd: list[str] | str, project_dir: Path):
    env = {**__import__("os").environ, "CLAUDE_PROJECT_DIR": str(project_dir)}
    if isinstance(cmd, str):
        bash = shutil.which("bash")
        argv = [bash, "-c", cmd] if bash else cmd
        return subprocess.run(argv, cwd=project_dir, capture_output=True, text=True, input="", env=env, shell=not bash)
    return subprocess.run(cmd, cwd=project_dir, capture_output=True, text=True, input="", env=env)


def check_repo(repo: Path) -> None:
    print(f"Checking {repo}\n")

    # 1. AGENTS.md: short, with links to detail
    agents = repo / "AGENTS.md"
    if need(agents.exists(), "AGENTS.md exists"):
        text = agents.read_text(encoding="utf-8")
        need(len(text.splitlines()) <= 60, f"AGENTS.md is short ({len(text.splitlines())} lines, limit 60)")
        links = [m for m in re.findall(r"\]\(([^)#]+)\)", text) if not m.startswith("http")]
        need(any((repo / m).exists() for m in links), "AGENTS.md links to a detail file in the repo (progressive disclosure)")
        need(bool(re.search(r"pytest|verify", text)), "AGENTS.md says how to run the checks")

    # 2. Git history shows phases
    log = run(["git", "log", "--format=%H %s"], repo)
    phases = []
    if log.returncode == 0:
        for line in log.stdout.splitlines():
            sha, _, subject = line.partition(" ")
            if re.match(r"phase\s*\d", subject, re.I):
                phases.append(sha)
    need(len(phases) >= 3, f"git history has at least 3 commits starting 'Phase N:' (found {len(phases)})")
    empty = [s for s in phases if not run(["git", "show", "--format=", "--name-only", s], repo).stdout.strip()]
    need(len(phases) >= 3 and not empty, "every phase commit changes files")

    # 3. Tests pass, and the agent added some
    started = test_count(STARTER)
    now = test_count(repo)
    need(now >= started + 4, f"at least 4 new tests were added ({now} now, {started} in the starter)")
    t = run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], repo)
    need(t.returncode == 0, "the repo's own tests pass" + ("" if t.returncode == 0 else "\n" + t.stdout[-600:]))

    # 4. The feature actually works (hidden acceptance test)
    if (repo / "notesbot" / "store.py").exists():
        a = run([sys.executable, "-c", ACCEPTANCE], repo)
        m = re.search(r"RESULT(\{.*\})", a.stdout)
        res = json.loads(m.group(1)) if m else {}
        for key, label in ACCEPT_NAMES.items():
            need(res.get(key) is True, f"acceptance: {label}")
    else:
        need(False, "acceptance: notesbot/store.py exists")

    # 5. Hardening: linter + type check configured, and a gate that blocks on a failing test
    py = (repo / "pyproject.toml").read_text(encoding="utf-8") if (repo / "pyproject.toml").exists() else ""
    need(("[tool.ruff" in py or (repo / "ruff.toml").exists()) and ("[tool.mypy" in py or (repo / "mypy.ini").exists()),
         "ruff and mypy are configured")
    if repo.exists():
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "copy"
            shutil.copytree(repo, copy, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"))
            hooks = hook_commands(copy)
            if hooks:
                clean = [gate_exit(copy, c, copy).returncode for c in hooks]
                (copy / "tests" / "test_zz_deliberate_failure.py").write_text("def test_fails() -> None:\n    assert False\n", encoding="utf-8")
                broken = [gate_exit(copy, c, copy).returncode for c in hooks]
                need(any(c == 0 for c in clean) and any(b == 2 for b in broken),
                     f"the hook passes on clean code (exit {clean}) and BLOCKS (exit 2) when a test fails (exit {broken})")
            else:
                scripts = [p for p in [copy / "scripts" / "verify.py", copy / "verify.py", copy / "scripts" / "check.py"] if p.exists()]
                if need(bool(scripts) and "verify" in (agents.read_text(encoding="utf-8") if agents.exists() else "").lower() + "verify",
                        "no .claude hook found: using the script route (a verify script exists)") and scripts:
                    clean = gate_exit(copy, [sys.executable, str(scripts[0])], copy).returncode
                    (copy / "tests" / "test_zz_deliberate_failure.py").write_text("def test_fails() -> None:\n    assert False\n", encoding="utf-8")
                    broken = gate_exit(copy, [sys.executable, str(scripts[0])], copy).returncode
                    need(clean == 0 and broken != 0, f"the verify script passes on clean code (exit {clean}) and fails on a failing test (exit {broken})")
                else:
                    need(False, "a hook or verify script blocks on a failing test")

    # 6. Review notes
    rv = repo / "REVIEW.md"
    points = []
    if rv.exists():
        points = [ln for ln in rv.read_text(encoding="utf-8").splitlines() if re.match(r"\s*([-*]|\d+\.)\s+\S", ln) and len(ln.split()) >= 6]
    need(len(points) >= 3, f"REVIEW.md lists at least 3 substantive points ({len(points)} found)")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    arg = sys.argv[1]
    if arg == "solution":
        sys.path.insert(0, str(LAB / "solution"))
        import build_reference

        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "reference"
            build_reference.build(target)
            check_repo(target)
    elif arg == "starter":
        check_repo(STARTER)
    else:
        repo = Path(arg).expanduser().resolve()
        if not repo.exists():
            print(f"{repo} does not exist")
            return 2
        check_repo(repo)
    if failures:
        print(f"\n{len(failures)} problem(s). Fix them, commit, and run the check again.")
        return 1
    print("\nAll checks passed. Now do the reflection questions in LAB.md, and read your own diff.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
