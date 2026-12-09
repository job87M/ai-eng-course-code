"""Build the reference repo, with its phase history:  python build_reference.py <empty folder>"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASES = ["model basics, retrieval and answers", "tools and agent", "evaluation and CLI", "harden and document"]


def build(target: Path) -> None:
    shutil.copytree(HERE.parent / "starter", target, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))

    def git(*args: str) -> None:
        subprocess.run(["git", "-c", "user.name=Reference", "-c", "user.email=ref@example.invalid",
                        "-c", "commit.gpgsign=false", *args], cwd=target, check=True, capture_output=True)

    git("init")
    git("add", "-A")
    git("commit", "-m", "Initial helpdesk")
    for n, title in enumerate(PHASES, 1):
        shutil.copytree(HERE / f"phase{n}", target, dirs_exist_ok=True)
        git("add", "-A")
        git("commit", "-m", f"Phase {n}: {title}")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
