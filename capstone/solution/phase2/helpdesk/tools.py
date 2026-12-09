"""The agent's tools (Lab 2). The model only asks; this code decides what runs."""
import ast
import json
import operator
from collections.abc import Callable

from helpdesk.retrieval import load_chunks, retrieve

BINARY: dict[type, Callable[[float, float], float]] = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def _walk(node: ast.expr) -> float:
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value  # type: ignore[return-value]
    if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
        return BINARY[type(node.op)](_walk(node.left), _walk(node.right))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_walk(node.operand)
    raise ValueError("only numbers, + - * / and brackets are allowed")


def calculator(expression: str) -> str:
    try:
        if len(expression) > 200:
            raise ValueError("expression too long")
        return str(_walk(ast.parse(expression, mode="eval").body))
    except Exception as e:
        return f"Error: {e}"


def search_notes(query: str) -> str:
    return "\n\n".join(retrieve(query, load_chunks())) or "Nothing relevant in the notes."


FUNCTIONS: dict[str, Callable[..., str]] = {"calculator": calculator, "search_notes": search_notes}


def run_tool(name: str, arguments: str) -> str:
    if name not in FUNCTIONS:
        return f"Error: unknown tool {name}"
    try:
        return FUNCTIONS[name](**json.loads(arguments or "{}"))
    except Exception as e:
        return f"Error: {e}"


def _spec(name: str, description: str, argument: str) -> dict[str, object]:
    return {"type": "function", "function": {"name": name, "description": description, "parameters": {
        "type": "object", "properties": {argument: {"type": "string"}}, "required": [argument]}}}


TOOL_SPECS = [
    _spec("calculator", "Evaluate arithmetic such as 17 * 43.", "expression"),
    _spec("search_notes", "Search the support team's notes.", "query"),
]
