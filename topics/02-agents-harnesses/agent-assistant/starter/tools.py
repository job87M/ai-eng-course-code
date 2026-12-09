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
    # TODO: parse with ast.parse(expression, mode="eval").body, walk the tree, allow only
    #       int/float constants and the operators in OPS. Return str(result) or "Error: ...".
    raise SystemExit("TODO: finish calculator() in tools.py")


FUNCTIONS = {"get_current_time": get_current_time, "calculator": calculator}


def run_tool(name: str, args_json: str) -> str:
    """Run one requested tool. A bad request must come back as text, never crash the loop."""
    # TODO: unknown name -> "Error: unknown tool ...". Bad JSON or wrong arguments -> "Error: ...".
    #       Otherwise parse args_json and call FUNCTIONS[name].
    raise SystemExit("TODO: finish run_tool() in tools.py")
