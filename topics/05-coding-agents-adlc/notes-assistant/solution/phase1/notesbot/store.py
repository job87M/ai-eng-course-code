"""Load the notes as one chunk per paragraph, and rank chunks by shared words."""
import re
from collections.abc import Sequence
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
STOPWORDS = {"the", "and", "for", "are", "can", "how", "what", "which", "does", "with", "from"}


def load_chunks(folder: Path = DATA) -> list[dict[str, str]]:
    return [
        {"source": f.name, "text": p.strip()}
        for f in sorted(folder.glob("*.md"))
        for p in f.read_text(encoding="utf-8").split("\n\n")
        if p.strip()
    ]


def words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]{3,}", text.lower()) if w not in STOPWORDS}


def score(question: str, text: str) -> int:
    return len(words(question) & words(text))


def retrieve(question: str, chunks: Sequence[dict[str, str]], top_k: int = 2) -> list[dict[str, str]]:
    return sorted(chunks, key=lambda c: score(question, c["text"]), reverse=True)[:top_k]


def filter_chunks(chunks: Sequence[dict[str, str]], source: str | None = None) -> list[dict[str, str]]:
    if source is None:
        return list(chunks)
    if source not in {c["source"] for c in chunks}:
        raise ValueError(f"unknown source: {source}")
    return [c for c in chunks if c["source"] == source]
