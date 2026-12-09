"""Shared helpers. You do not need to edit this file.

Embeddings use OpenAI (OPENAI_API_KEY); answers use OpenRouter (OPENROUTER_API_KEY), as in Topic 3.
LAB_MOCK=1 replaces both with offline fakes: the numbers are then invented.
"""
import hashlib
import json
import math
import os
import re
import time
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[5] / ".env")  # .env in the aCourses folder

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
MOCK = os.getenv("LAB_MOCK") == "1"
EMBED_MODEL = os.getenv("OPENAI_EMBED_MODEL", "text-embedding-3-small")
NOTES = (HERE / "notes.md").read_text(encoding="utf-8")
GOLDEN = [json.loads(x) for x in (HERE / "golden.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
MODELS = json.loads((HERE / "models.json").read_text(encoding="utf-8"))["models"]


def save(name: str, data: dict) -> None:
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / name).write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"saved output/{name}")


def load(name: str) -> dict:
    p = OUTPUT / name
    if not p.exists():
        raise SystemExit(f"output/{name} is missing. Run the earlier step first.")
    return json.loads(p.read_text(encoding="utf-8"))


def passes(answer: str, item: dict) -> bool:
    return all(s.lower() in (answer or "").lower() for s in item["must_contain"])


def cosine(a: list[float], b: list[float]) -> float:
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b)) / norm if norm else 0.0


def embed(texts: list[str]) -> list[list[float]]:
    if MOCK:  # hashed bag of words: texts that share words end up close
        vectors = []
        for text in texts:
            v = [0.0] * 256
            for word in re.findall(r"[a-z0-9]{3,}", text.lower()):
                v[int(hashlib.md5(word.encode()).hexdigest(), 16) % 256] += 1.0
            vectors.append(v)
        return vectors
    from openai import OpenAI

    return [d.embedding for d in OpenAI().embeddings.create(model=EMBED_MODEL, input=texts).data]


def ask(model: str, question: str, context: str | None) -> dict:
    """One answer. context=None is the closed-book baseline."""
    system = "Answer in one short sentence. If you do not know, say you do not know."
    user = question if context is None else f"Use ONLY this context.\n\nContext:\n{context}\n\nQuestion: {question}"
    if MOCK:
        text = context if context else "I do not know."
        return {"answer": text, "seconds": 0.2 + len(model) / 100, "input_tokens": len(user) // 4 + 15, "output_tokens": 20}
    from openai import OpenAI

    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        raise SystemExit("OPENROUTER_API_KEY is not set. See setup/README.md (or use LAB_MOCK=1).")
    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=key)
    start = time.time()
    r = client.chat.completions.create(
        model=model, temperature=0, max_tokens=800,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
    )
    return {"answer": r.choices[0].message.content or "", "seconds": time.time() - start,
            "input_tokens": r.usage.prompt_tokens, "output_tokens": r.usage.completion_tokens}
