"""Answer from retrieved chunks. `generate` is passed in, so tests never need a model."""
from collections.abc import Callable, Sequence

from notesbot.store import filter_chunks, retrieve, score

Generate = Callable[[str, str], str]  # (question, context) -> answer
UNKNOWN = "I don't know."


def quote_best(question: str, context: str) -> str:
    """The offline stand-in for a model: quote the best chunk."""
    return context.split("\n\n")[0]


def answer_question(
    question: str,
    chunks: Sequence[dict[str, str]],
    generate: Generate = quote_best,
    source: str | None = None,
    min_score: int = 1,
) -> dict[str, object]:
    candidates = filter_chunks(chunks, source)
    found = [c for c in retrieve(question, candidates) if score(question, c["text"]) >= min_score]
    if not found:
        return {"answer": UNKNOWN, "sources": []}
    context = "\n\n".join(c["text"] for c in found)
    return {"answer": generate(question, context), "sources": sorted({c["source"] for c in found})}
