"""Shared helpers. You do not need to edit this file.

The server is chosen by config only: LOCAL_BASE_URL and LOCAL_API_KEY (default: Ollama).
LAB_MOCK=1 uses a fake model, so no server is needed; its results are invented.
"""
import json
import os
import time
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[5] / ".env")  # .env in the aCourses folder

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
MOCK = os.getenv("LAB_MOCK") == "1"
BASE_URL = os.getenv("LOCAL_BASE_URL", "http://localhost:11434/v1")
API_KEY = os.getenv("LOCAL_API_KEY", "ollama")  # Ollama ignores it, but the client wants one
QUESTIONS = [json.loads(x) for x in (HERE / "questions.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
MODELS = json.loads((HERE / "models.json").read_text(encoding="utf-8"))["models"]


def save(name: str, data: dict) -> None:
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / name).write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"saved output/{name}")


def chat(model: str, messages: list[dict]) -> tuple[str, float]:
    """Return (reply text, seconds)."""
    if MOCK:
        q = messages[1]["content"]
        item = next((x for x in QUESTIONS if x["question"] == q), None)
        reply = {"rationale": "recalled fact", "answer": item["must_contain"] if item else "unsure",
                 "confidence": "high", "sources_hint": "general knowledge"}
        return json.dumps(reply), 0.5
    from openai import OpenAI

    client = OpenAI(base_url=BASE_URL, api_key=API_KEY, timeout=600)
    start = time.time()
    r = client.chat.completions.create(
        model=model, messages=messages, temperature=0, max_tokens=1500,
        response_format={"type": "json_object"},
    )
    return r.choices[0].message.content or "", time.time() - start
