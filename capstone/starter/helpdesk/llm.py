"""One model door for any OpenAI-compatible server, plus a fake model. Provided: do not edit.

Settings come from the environment (or a .env file in the folder you run from):
    LLM_MODEL      default llama3.2
    LLM_BASE_URL   default http://localhost:11434/v1 (Ollama). Set it to "openai" for OpenAI itself.
    LLM_API_KEY    default OPENAI_API_KEY, else "ollama"
    LLM_MOCK=1     use the fake model: free and repeatable, but its answers are scripted
"""
import json
import os
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

load_dotenv(Path.cwd() / ".env")


@dataclass
class Settings:
    model: str
    base_url: str | None
    api_key: str
    mock: bool

    @classmethod
    def from_env(cls, model: str | None = None, base_url: str | None = None) -> "Settings":
        url = base_url or os.getenv("LLM_BASE_URL", "http://localhost:11434/v1")
        return cls(
            model=model or os.getenv("LLM_MODEL") or "llama3.2",
            base_url=None if url == "openai" else url,
            api_key=os.getenv("LLM_API_KEY") or os.getenv("OPENAI_API_KEY") or "ollama",
            mock=os.getenv("LLM_MOCK") == "1",
        )


@dataclass
class ToolCall:
    id: str
    name: str
    arguments: str  # JSON text, exactly as the model sent it


@dataclass
class Reply:
    text: str
    tool_calls: list[ToolCall] = field(default_factory=list)


def assistant_message(reply: Reply) -> dict[str, Any]:
    """The model's turn, ready to append to the history."""
    message: dict[str, Any] = {"role": "assistant", "content": reply.text}
    if reply.tool_calls:
        message["tool_calls"] = [
            {"id": c.id, "type": "function", "function": {"name": c.name, "arguments": c.arguments}}
            for c in reply.tool_calls
        ]
    return message


def tool_message(call: ToolCall, result: str) -> dict[str, Any]:
    return {"role": "tool", "tool_call_id": call.id, "content": result}


class LLM:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.input_tokens = 0
        self.output_tokens = 0
        self.seconds = 0.0

    def chat(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None,
             json_mode: bool = False) -> Reply:
        if self.settings.mock:
            reply = _fake(messages, tools, json_mode)
            self.input_tokens += len(json.dumps(messages)) // 4
            self.output_tokens += len(reply.text) // 4 + 1
            return reply
        from openai import OpenAI

        client = OpenAI(base_url=self.settings.base_url, api_key=self.settings.api_key, timeout=600)
        request: dict[str, Any] = {"model": self.settings.model, "messages": messages}
        if tools:
            request["tools"] = tools
        if json_mode:
            request["response_format"] = {"type": "json_object"}
        start = time.time()
        response = client.chat.completions.create(**request)
        self.seconds += time.time() - start
        if response.usage:
            self.input_tokens += response.usage.prompt_tokens
            self.output_tokens += response.usage.completion_tokens
        message = response.choices[0].message
        calls = [ToolCall(c.id, c.function.name, c.function.arguments)
                 for c in message.tool_calls or [] if c.type == "function"]
        return Reply(message.content or "", calls)


def _fake(messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None, json_mode: bool) -> Reply:
    users = [m["content"] for m in messages if m["role"] == "user"]
    last = users[-1]
    if json_mode:
        context = last.split("Context:", 1)[-1].split("Question:")[0].strip() if "Context:" in last else ""
        return Reply(json.dumps({"rationale": "taken from the context", "answer": context or "I don't know.",
                                 "confidence": "high" if context else "low"}))
    if tools:
        results = [m["content"] for m in messages if m["role"] == "tool"]
        if results:
            return Reply(f"The result is {results[-1]}")
        maths = re.search(r"\d[\d\s.+\-*/()]*[+\-*/][\d\s.+\-*/()]*\d", last)
        if maths:
            return Reply("", [ToolCall("c1", "calculator", json.dumps({"expression": maths.group(0)}))])
        return Reply("", [ToolCall("c1", "search_notes", json.dumps({"query": last}))])
    if "my name?" in last.lower():
        name = re.search(r"my name is (\w+)", " ".join(users), re.I)
        return Reply(f"Your name is {name.group(1)}." if name else "I don't know your name.")
    return Reply("I don't know.")
