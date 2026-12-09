"""The tools. The model only asks; this code decides what actually runs."""
import ast
import json
import operator

from common import get_current_time

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
       ast.USub: operator.neg}


def calculator(expression: str) -> str:
    """Evaluate + - * / and brackets. Anything else returns a string starting 'Error:'.

    The original course-code version used eval(), which lets a model (or whoever wrote the text it
    read) run code on your machine. Walk the syntax tree and allow only what you listed.
    """
    def walk(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.operand))
        raise ValueError("only numbers, + - * / and brackets are allowed")

    try:
        if len(expression) > 200:
            raise ValueError("expression too long")
        return str(walk(ast.parse(expression, mode="eval").body))
    except Exception as e:
        return f"Error: {e}"


FUNCTIONS = {"get_current_time": get_current_time, "calculator": calculator}


def run_tool(name: str, args_json: str) -> str:
    """Run one requested tool. A bad request must come back as text, never crash the loop."""
    if name not in FUNCTIONS:
        return f"Error: unknown tool {name}"
    try:
        return FUNCTIONS[name](**json.loads(args_json or "{}"))
    except Exception as e:
        return f"Error: {e}"
