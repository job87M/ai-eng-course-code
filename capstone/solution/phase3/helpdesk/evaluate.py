"""Score the assistant against a closed-book baseline, and price the run (Lab 3)."""
import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from helpdesk.answer import answer_question
from helpdesk.llm import LLM
from helpdesk.retrieval import DATA, load_chunks


def load_golden(path: Path = DATA / "golden.jsonl") -> list[dict[str, Any]]:
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def evaluate(
    llm: LLM, golden: Sequence[dict[str, Any]], price_in: float = 0.0, price_out: float = 0.0
) -> dict[str, Any]:
    """Prices are dollars per MILLION tokens. Token and cost figures cover the RAG answers only."""
    chunks = load_chunks()
    baseline = 0
    for item in golden:  # closed book: the question alone
        reply = llm.chat([{"role": "user", "content": item["question"]}])
        baseline += item["must_contain"].lower() in reply.text.lower()
    start_in, start_out, start_s = llm.input_tokens, llm.output_tokens, llm.seconds
    wrong = []
    for item in golden:
        answer, _ = answer_question(item["question"], llm, chunks)
        if item["must_contain"].lower() not in answer.answer.lower():
            wrong.append(item["id"])
    n = len(golden)
    tokens_in, tokens_out = llm.input_tokens - start_in, llm.output_tokens - start_out
    cost = tokens_in / 1e6 * price_in + tokens_out / 1e6 * price_out
    return {"n": n, "accuracy": (n - len(wrong)) / n, "baseline_accuracy": baseline / n,
            "input_tokens": tokens_in, "output_tokens": tokens_out, "cost_per_1000": cost / n * 1000,
            "avg_seconds": (llm.seconds - start_s) / n, "wrong": wrong}
