"""Shared helpers. You do not need to edit this file. Set LAB_MOCK=1 for a scripted fake model."""
import json
import os
import re
from pathlib import Path
from types import SimpleNamespace

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[5] / ".env")  # .env in the aCourses folder

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
GREETING = os.getenv("GREETING", "Hello from my first AI project")
HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
MOCK = os.getenv("LAB_MOCK") == "1"


def save(name: str, data: dict) -> None:
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / name).write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"saved output/{name}")


def get_client():
    if MOCK:
        return SimpleNamespace(responses=SimpleNamespace(create=_create, parse=_parse))
    from openai import OpenAI

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY is not set. See setup/README.md (or use LAB_MOCK=1).")
    return OpenAI()


def _text(inp) -> str:
    return inp if isinstance(inp, str) else "\n".join(m["content"] for m in inp)


def _create(model, input, **kw):
    last = input if isinstance(input, str) else input[-1]["content"]
    name = re.search(r"my name is (\w+)", _text(input), re.I)
    if "my name?" in last.lower():
        reply = f"Your name is {name.group(1)}." if name else "I do not know your name."
    else:
        reply = "Hello! I am a mock model."
    usage = SimpleNamespace(input_tokens=len(_text(input)) // 4 + 7, output_tokens=len(reply) // 4 + 1)
    return SimpleNamespace(output_text=reply, usage=usage)


def _parse(model, input, text_format, **kw):
    return SimpleNamespace(output_parsed=text_format(rationale="The user reports a double charge.", category="billing"))
