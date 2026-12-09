"""The research assistant: validated, structured answers from a local model.

Usage: python assistant.py "your question"
"""
import sys
from typing import Literal

from pydantic import BaseModel, ValidationError

from common import MODELS, chat

SYSTEM = (
    "You are a careful research assistant. If you are unsure, say so. Reply ONLY with JSON with these "
    'keys, in this order: "rationale", "answer", "confidence" (high, medium or low), "sources_hint". '
    "All values are strings."
)


class ResearchAnswer(BaseModel):
    rationale: str  # first, so the model reasons before it answers (Topic 1)
    answer: str
    confidence: Literal["high", "medium", "low"]
    sources_hint: str


def ask(question: str, model: str, tries: int = 2) -> tuple[ResearchAnswer | None, float]:
    """Ask; if the reply does not validate, send the error back and try once more.
    Returns (answer or None, total seconds)."""
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    total = 0.0
    for _ in range(tries):
        raw, seconds = chat(model, messages)
        total += seconds
        try:
            return ResearchAnswer.model_validate_json(raw), total
        except ValidationError as e:
            messages += [{"role": "assistant", "content": raw},
                         {"role": "user", "content": f"That did not validate: {e}. Reply with corrected JSON only."}]
    return None, total


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or input("Your question: ")
    result, seconds = ask(question, MODELS[0]["tag"])
    print(result.model_dump_json(indent=2) if result else "No valid answer.")
    print(f"({seconds:.1f}s on {MODELS[0]['tag']})")
