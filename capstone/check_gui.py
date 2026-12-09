"""Check the bonus GUI (needs gradio). Uses the fake model.

    python check_gui.py <path-to-your-helpdesk-repo>
    python check_gui.py solution
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

TEST = r'''
import urllib.request
from helpdesk import gui

def need(ok, message):
    print(("[pass] " if ok else "[FAIL] ") + message)
    if not ok:
        need.failed = True
need.failed = False

need("30" in gui.ask("When do password reset links expire?"), "Ask answers from the notes")
need("first" in gui.ask("   ").lower(), "Ask handles an empty question")
result = gui.agent("What is 17 * 43?")
need("731" in result and "calculator" in result, "Agent shows the result and the tool call")
history, box = gui.chat("My name is Ada", [])
history, box = gui.chat("What is my name?", history)
need("Ada" in history[-1]["content"] and box == "", "Chat remembers, and clears the text box")
need("Ada" not in gui.chat("What is my name?", [])[0][-1]["content"], "a new session starts with no memory")
need("accuracy" in gui.score(), "Evaluate reports accuracy")

app = gui.build_app()
_, url, share = app.launch(server_name="127.0.0.1", prevent_thread_lock=True, quiet=True)
with urllib.request.urlopen(url, timeout=30) as response:
    need(response.status == 200, "the page is served")
need(not share, "no public share link")
app.close()
raise SystemExit(1 if need.failed else 0)
'''


def check(repo: Path) -> int:
    if not (repo / "helpdesk" / "gui.py").exists():
        print("[FAIL] helpdesk/gui.py exists")
        return 1
    env = {**os.environ, "LLM_MOCK": "1", "PYTHONPATH": str(repo), "GRADIO_ANALYTICS_ENABLED": "False",
           "PYTHONDONTWRITEBYTECODE": "1"}
    code = subprocess.run([sys.executable, "-c", TEST], cwd=repo, env=env, timeout=300).returncode
    source = (repo / "helpdesk" / "gui.py").read_text(encoding="utf-8")
    safe = "share=True" not in source and "0.0.0.0" not in source
    print(("[pass] " if safe else "[FAIL] ") + "gui.py does not expose the app beyond this machine")
    print("\nGUI checks passed." if code == 0 and safe else "\nFix the failures above.")
    return 0 if code == 0 and safe else 1


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] != "solution":
        return check(Path(sys.argv[1]).expanduser().resolve())
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(HERE / "solution"))
    import build_reference

    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "reference"
        build_reference.build(target)
        shutil.copytree(HERE / "solution" / "bonus", target, dirs_exist_ok=True)
        return check(target)


if __name__ == "__main__":
    raise SystemExit(main())
