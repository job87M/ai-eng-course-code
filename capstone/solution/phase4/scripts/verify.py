"""The gate: lint, type check, tests. Exit 0 if all pass, 2 if any fail.

Used by the Stop hook in .claude/settings.json: exit code 2 blocks the agent from finishing and
sends the output (on stderr) back to it. Run it yourself too: python scripts/verify.py
"""
import json
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKS = [
    ("lint", [sys.executable, "-m", "ruff", "check", "."]),
    ("types", [sys.executable, "-m", "mypy"]),
    ("tests", [sys.executable, "-m", "pytest", "-q"]),
]


def already_blocked() -> bool:
    """True if the hook input says the harness already blocked once (so we must not loop forever).

    A hook passes JSON on stdin. Read it with a short timeout so a plain `python scripts/verify.py`
    in a pipe never hangs waiting for input.
    """
    if sys.stdin is None or sys.stdin.isatty():
        return False
    box: list[str] = []
    reader = threading.Thread(target=lambda: box.append(sys.stdin.read()), daemon=True)
    reader.start()
    reader.join(1.0)
    try:
        return bool(box) and bool(json.loads(box[0]).get("stop_hook_active"))
    except ValueError:
        return False


def main() -> int:
    if already_blocked():
        return 0  # already blocked once: do not trap the agent in a loop
    failed = []
    for name, cmd in CHECKS:
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if result.returncode != 0:
            failed.append(name)
            print(f"--- {name} FAILED ---\n{result.stdout}{result.stderr}", file=sys.stderr)
    if failed:
        print(f"verify: FAILED ({', '.join(failed)}). Fix these before finishing.", file=sys.stderr)
        return 2
    print("verify: all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
