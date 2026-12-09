"""Shared helpers. You do not need to edit this file. Set LAB_MOCK=1 for a scripted fake model."""
import json
import os
import re
from datetime import datetime
from pathlib import Path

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
    """Returns the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def multiply(a: float, b: float) -> str:
    """Multiplies two numbers."""
    return f"{a * b:g}"


def tokens_used(messages) -> int:
    """Total tokens across the model's replies."""
    return sum((getattr(m, "usage_metadata", None) or {}).get("total_tokens", 0) for m in messages)


def get_chat_model():
    if MOCK:
        return _mock_chat_model()
    from langchain_openai import ChatOpenAI

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY is not set. See setup/README.md (or use LAB_MOCK=1).")
    return ChatOpenAI(model=MODEL, use_responses_api=True)


def _mock_chat_model():
    from langchain_core.language_models.chat_models import BaseChatModel
    from langchain_core.messages import AIMessage
    from langchain_core.outputs import ChatGeneration, ChatResult

    class FakeModel(BaseChatModel):
        tool_names: list = []

        @property
        def _llm_type(self) -> str:
            return "fake"

        def bind_tools(self, tools, **kw):
            return self.model_copy(update={"tool_names": [t["name"] if isinstance(t, dict) else t.name for t in tools]})

        def _generate(self, messages, stop=None, run_manager=None, **kw):
            task = next(m.content for m in messages if m.type == "human")
            results = [m.content for m in messages if m.type == "tool"]
            n = max(1, sum(len(str(m.content)) for m in messages) // 4) + 20 * len(self.tool_names)
            usage = {"input_tokens": n, "output_tokens": 10, "total_tokens": n + 10}
            numbers = re.findall(r"\d+", task)
            calls = []
            if self.tool_names and not results:
                if re.search(r"\btime\b", task.lower()):
                    calls = [{"name": "get_current_time", "args": {}, "id": "c1"}]
                elif len(numbers) >= 2:
                    calls = [{"name": "multiply", "args": {"a": int(numbers[0]), "b": int(numbers[1])}, "id": "c1"}]
            text = "" if calls else (f"The result is {results[-1]}." if results else "A harness is the code around a model.")
            msg = AIMessage(content=text, tool_calls=calls, usage_metadata=usage)
            return ChatResult(generations=[ChatGeneration(message=msg)])

    return FakeModel()
