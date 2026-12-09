"""A validated, rationale-first answer from the team notes (Labs 1, 3 and 4)."""
from collections.abc import Sequence
from typing import Literal

from pydantic import BaseModel, ValidationError

from helpdesk.llm import LLM
from helpdesk.retrieval import retrieve

SYSTEM = (
    "You answer support-team questions using ONLY the context. If the answer is not there, say you do not know. "
    'Reply only with JSON: {"rationale": "...", "answer": "...", "confidence": "high|medium|low"}. '
    "All values are strings."
)


class Answer(BaseModel):
    rationale: str
    answer: str
    confidence: Literal["high", "medium", "low"]


def unknown(reason: str) -> Answer:
    return Answer(rationale=reason, answer="I don't know.", confidence="low")


def answer_question(question: str, llm: LLM, chunks: Sequence[str]) -> tuple[Answer, list[str]]:
    """Returns the answer and the chunks it was given."""
    found = retrieve(question, chunks)
    if not found:
        return unknown("nothing relevant in the notes"), []
    context = "\n\n".join(found)
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}]
    for _ in range(2):
        reply = llm.chat(messages, json_mode=True)
        try:
            return Answer.model_validate_json(reply.text), found
        except ValidationError as e:
            retry = f"Context:\n{context}\n\nQuestion: {question}\n\nInvalid reply: {e}. Send correct JSON."
            messages += [{"role": "assistant", "content": reply.text}, {"role": "user", "content": retry}]
    return unknown("the model did not return a valid answer"), found
