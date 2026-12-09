"""Check your capstone repo.

    python check.py <path-to-your-helpdesk-repo>
    python check.py solution        (builds the reference repo in a temp folder and checks that)
    python check.py starter         (the untouched starter: expected to fail)

It uses the fake model, so it is free and repeatable. It cannot tell whether your numbers are true,
your review honest or your brief persuasive. Show those to a person.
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
from helpdesk.llm import LLM, Settings, Reply, ToolCall

def fake():
    return LLM(Settings(model="fake", base_url=None, api_key="x", mock=True))

class Scripted:
    def __init__(self, *replies):
        self.replies, self.seen = list(replies), []
        self.input_tokens = self.output_tokens = 0
        self.seconds = 0.0
    def chat(self, messages, tools=None, json_mode=False):
        self.seen.append(list(messages))
        return self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]

def memory():
    from helpdesk.memory import Conversation
    c = Conversation(fake())
    c.ask("My name is Ada")
    return "Ada" in c.ask("What is my name?")
check("memory", memory)
def trimmed():
    from helpdesk.memory import Conversation
    c = Conversation(fake(), max_messages=4)
    for i in range(5):
        c.ask("message %d" % i)
    return len(c.history) <= 4
check("trimmed", trimmed)
def fields():
    from helpdesk.answer import Answer
    return list(Answer.model_fields) == ["rationale", "answer", "confidence"]
check("fields", fields)
def grounded():
    from helpdesk.answer import answer_question
    from helpdesk.retrieval import load_chunks
    a, s = answer_question("When do password reset links expire?", fake(), load_chunks())
    return "30" in a.answer and bool(s)
check("grounded", grounded)
def unknown():
    from helpdesk.answer import answer_question
    from helpdesk.retrieval import load_chunks
    m = Scripted(Reply("should not be used"))
    a, s = answer_question("zebra migration", m, load_chunks())
    return a.answer == "I don't know." and s == [] and m.seen == []
check("unknown", unknown)
def retries():
    from helpdesk.answer import answer_question
    from helpdesk.retrieval import load_chunks
    good = json.dumps({"rationale": "r", "answer": "30 minutes", "confidence": "high"})
    m = Scripted(Reply("not json"), Reply(good))
    a, _ = answer_question("When do password reset links expire?", m, load_chunks())
    return a.answer == "30 minutes" and len(m.seen) == 2
check("retries", retries)
def calc():
    from helpdesk.tools import calculator
    return calculator("17 * 43") == "731" and all(calculator(x).startswith("Error") for x in ("__import__('os')", "9**9**9"))
check("calc", calc)
def bad_tool():
    from helpdesk.tools import run_tool
    return run_tool("nope", "{}").startswith("Error") and run_tool("calculator", "{bad").startswith("Error")
check("bad_tool", bad_tool)
def agent():
    from helpdesk.agent import run_agent
    r = run_agent("What is 17 * 43?", fake())
    return "731" in r.answer and r.tool_calls[0]["name"] == "calculator" and not r.stopped_by_limit
check("agent", agent)
def limit():
    from helpdesk.agent import run_agent
    m = Scripted(Reply("", [ToolCall("c", "calculator", '{"expression": "1+1"}')]))
    r = run_agent("loop", m, max_steps=3)
    return r.stopped_by_limit and len(m.seen) == 3
check("limit", limit)
def report():
    from helpdesk.evaluate import evaluate, load_golden
    r = evaluate(fake(), load_golden(), price_in=1.0, price_out=2.0)
    want = (r["input_tokens"] * 1.0 + r["output_tokens"] * 2.0) / 1e6 / r["n"] * 1000
    return r["n"] == 8 and r["accuracy"] > r["baseline_accuracy"] and want > 0 and abs(r["cost_per_1000"] - want) < 1e-6
check("report", report)
def cli():
    p = subprocess.run([sys.executable, "-m", "helpdesk", "--model", "some-model", "ask", "When do password reset links expire?"], capture_output=True, text=True)
    return p.returncode == 0 and "some-model" in p.stdout.splitlines()[0] and "30" in p.stdout
check("cli", cli)
print("RESULT" + json.dumps(res))
'''

ACCEPT_NAMES = {
    "memory": "Lab 1: the conversation remembers a name",
    "trimmed": "Lab 1: history is trimmed to max_messages",
    "fields": "Lab 4: Answer has rationale, answer, confidence, in that order",
    "grounded": "Lab 3: answers come from the notes",
    "unknown": "Lab 5: nothing relevant gives \"I don't know.\" without calling the model",
    "retries": "Lab 4: an invalid reply is retried",
    "calc": "Lab 2: the calculator does arithmetic and refuses everything else",
    "bad_tool": "Lab 2: bad tool requests come back as Error text",
    "agent": "Lab 2: the agent calls the calculator and answers",
    "limit": "Lab 2: the agent stops at max_steps",
    "report": "Lab 3: evaluate beats the closed-book baseline and prices the run",
    "cli": "Lab 4: --model changes the model, shown on the first line",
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

    # 0. Provided files untouched
    for name in ("helpdesk/llm.py", "data/notes.md", "data/golden.jsonl"):
        mine, theirs = repo / name, STARTER / name
        need(mine.exists() and mine.read_text(encoding="utf-8") == theirs.read_text(encoding="utf-8"), f"provided file {name} is unchanged")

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
    need(now >= started + 8, f"at least 8 new tests were added ({now} now, {started} in the starter)")
    t = run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], repo)
    need(t.returncode == 0, "the repo's own tests pass" + ("" if t.returncode == 0 else "\n" + t.stdout[-600:]))

    # 4. The feature actually works (hidden acceptance test)
    if (repo / "helpdesk" / "llm.py").exists():
        a = run([sys.executable, "-c", ACCEPTANCE], repo, env={**__import__("os").environ, "LLM_MOCK": "1"})
        m = re.search(r"RESULT(\{.*\})", a.stdout)
        res = json.loads(m.group(1)) if m else {}
        for key, label in ACCEPT_NAMES.items():
            need(res.get(key) is True, f"acceptance: {label}")
    else:
        need(False, "acceptance: helpdesk/llm.py exists")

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


def check_documents(repo: Path) -> None:
    for name, least in (("docs/MODEL_CHOICE.md", 60), ("FDE_BRIEF.md", 200)):
        p = repo / name
        count = len(p.read_text(encoding="utf-8").split()) if p.exists() else 0
        need(count >= least, f"{name} has real content ({count} words, at least {least})")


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
            check_documents(target)
    elif arg == "starter":
        check_repo(STARTER)
        check_documents(STARTER)
    else:
        repo = Path(arg).expanduser().resolve()
        if not repo.exists():
            print(f"{repo} does not exist")
            return 2
        check_repo(repo)
        check_documents(repo)
    if failures:
        print(f"\n{len(failures)} problem(s). Fix them, commit, and run the check again.")
        return 1
    print("\nAll checks passed. Now do the reflection questions in LAB.md, and read your own diff.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
