"""Answer from retrieved chunks. `generate` is passed in, so tests never need a model."""
from collections.abc import Callable, Sequence

from notesbot.store import retrieve

Generate = Callable[[str, str], str]  # (question, context) -> answer


def quote_best(question: str, context: str) -> str:
    """The offline stand-in for a model: quote the best chunk."""
    return context.split("\n\n")[0]


def answer_question(question: str, chunks: Sequence[dict[str, str]], generate: Generate = quote_best) -> dict[str, object]:
    found = retrieve(question, chunks)
    context = "\n\n".join(c["text"] for c in found)
    return {"answer": generate(question, context), "sources": sorted({c["source"] for c in found})}
