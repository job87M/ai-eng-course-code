"""The model is stateless: memory is the history we send again, with a budget (Lab 1)."""
from typing import Any

from helpdesk.llm import LLM

SYSTEM = "You are a helpful assistant for a support team."


class Conversation:
    def __init__(self, llm: LLM, max_messages: int = 6) -> None:
        self.llm = llm
        self.max_messages = max_messages
        self.history: list[dict[str, Any]] = []

    def ask(self, text: str) -> str:
        self.history.append({"role": "user", "content": text})
        reply = self.llm.chat([{"role": "system", "content": SYSTEM}, *self.history]).text
        self.history.append({"role": "assistant", "content": reply})
        del self.history[: -self.max_messages]
        return reply
