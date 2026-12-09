"""Build the reference repo, with its phase history:  python build_reference.py <empty folder>"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def build(target: Path) -> None:
    shutil.copytree(HERE.parent / "starter", target, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))

    def git(*args: str) -> None:
        subprocess.run(["git", "-c", "user.name=Reference", "-c", "user.email=ref@example.invalid",
                        "-c", "commit.gpgsign=false", *args], cwd=target, check=True, capture_output=True)

    def commit(message: str) -> None:
        git("add", "-A")
        git("commit", "-m", message)

    git("init")
    commit("Initial notesbot")
    shutil.copy(HERE / "AGENTS.md", target / "AGENTS.md")
    (target / "docs").mkdir()
    shutil.copy(HERE / "architecture.md", target / "docs" / "architecture.md")
    commit("Add AGENTS.md")
    for n, title in ((1, "filter by source"), (2, "unknown answers and --source"), (3, "ruff, mypy and a verify gate")):
        shutil.copytree(HERE / f"phase{n}", target, dirs_exist_ok=True)
        commit(f"Phase {n}: {title}")
    shutil.copy(HERE / "REVIEW.md", target / "REVIEW.md")
    commit("Review notes")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
