"""Shared helpers. You do not need to edit this file. Set LAB_MOCK=1 for a scripted fake model."""
import json
import os
import re
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[5] / ".env")  # .env in the aCourses folder

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
MOCK = os.getenv("LAB_MOCK") == "1"


def save(name: str, data: dict) -> None:
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / name).write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"saved output/{name}")


def get_current_time() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _spec(name, description, props):
    return {"type": "function", "name": name, "description": description,
            "parameters": {"type": "object", "properties": props, "required": list(props)}}


TOOL_SPECS = [
    _spec("get_current_time", "Returns the current date and time.", {}),
    _spec("calculator", "Evaluates a simple math expression such as 17 * 43.",
          {"expression": {"type": "string"}}),
]


def get_client():
    if MOCK:
        return SimpleNamespace(responses=SimpleNamespace(create=_mock_create))
    from openai import OpenAI

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY is not set. See setup/README.md (or use LAB_MOCK=1).")
    return OpenAI()


def _mock_create(model, input, tools=None, **kw):
    """Calls one tool for a time or maths question, then repeats the tool's output."""
    get = lambda x, k: x.get(k) if isinstance(x, dict) else getattr(x, k, None)
    task = next(get(i, "content") for i in input if get(i, "role") == "user")
    results = [get(i, "output") for i in input if get(i, "type") == "function_call_output"]
    if not results:
        maths = re.search(r"\d[\d\s.+\-*/()]*[\d)]", task)
        if re.search(r"\btime\b", task.lower()):
            name, args = "get_current_time", {}
        else:
            name, args = "calculator", {"expression": maths.group(0) if maths else "1+1"}
        call = SimpleNamespace(type="function_call", name=name, arguments=json.dumps(args), call_id="c1")
        return SimpleNamespace(output=[call], output_text="")
    text = f"The result is {results[-1]}."
    return SimpleNamespace(output=[SimpleNamespace(type="message", role="assistant", content=text)], output_text=text)
