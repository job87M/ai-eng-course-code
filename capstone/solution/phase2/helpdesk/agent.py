"""The loop, with a step limit (Lab 2)."""
from dataclasses import dataclass, field
from typing import Any

from helpdesk.llm import LLM, assistant_message, tool_message
from helpdesk.tools import TOOL_SPECS, run_tool

SYSTEM = "You help a support team. Use search_notes for team rules and calculator for arithmetic."


@dataclass
class AgentResult:
    answer: str
    tool_calls: list[dict[str, str]] = field(default_factory=list)
    stopped_by_limit: bool = False


def run_agent(task: str, llm: LLM, max_steps: int = 5) -> AgentResult:
    messages: list[dict[str, Any]] = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": task}]
    made: list[dict[str, str]] = []
    for _ in range(max_steps):
        reply = llm.chat(messages, tools=TOOL_SPECS)
        if not reply.tool_calls:
            return AgentResult(reply.text, made)
        messages.append(assistant_message(reply))
        for call in reply.tool_calls:
            result = run_tool(call.name, call.arguments)
            made.append({"name": call.name, "arguments": call.arguments, "result": result})
            messages.append(tool_message(call, result))
    return AgentResult("I could not finish within the step limit.", made, True)
