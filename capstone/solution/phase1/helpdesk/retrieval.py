"""One chunk per paragraph, ranked by shared words (Lab 5)."""
import re
from collections.abc import Sequence
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
STOPWORDS = {"the", "and", "for", "are", "can", "how", "what", "which", "does", "with", "from", "many", "after"}


def load_chunks(path: Path = DATA / "notes.md") -> list[str]:
    return [p.strip() for p in path.read_text(encoding="utf-8").split("\n\n") if p.strip()]


def words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]{3,}", text.lower()) if w not in STOPWORDS}


def retrieve(question: str, chunks: Sequence[str], top_k: int = 2, min_score: int = 1) -> list[str]:
    wanted = words(question)
    scored = [(len(wanted & words(c)), c) for c in chunks]
    ranked = sorted((s for s in scored if s[0] >= min_score), key=lambda s: s[0], reverse=True)
    return [c for _, c in ranked[:top_k]]
