"""Step 1: the agent loop. Usage: python step1_agent.py   (add --chat to talk to it)"""
import sys

from common import MODEL, TOOL_SPECS, get_client, save
from tools import run_tool

MAX_STEPS = 5


def run_agent(question: str) -> dict:
    client = get_client()
    items = [{"role": "user", "content": question}]
    calls_made = []
    for step in range(MAX_STEPS):
        # TODO: ask the model with tools=TOOL_SPECS; add response.output to items; if there are
        #       no function_call items, return {"answer", "calls", "steps"}; otherwise run each
        #       with run_tool, record {"name", "result"} and append a function_call_output.
        raise SystemExit("TODO: finish the loop in step1_agent.py")
    return {"answer": "I could not finish in time.", "calls": calls_made, "steps": MAX_STEPS}


if "--chat" in sys.argv:
    while (q := input("You: ").strip()).lower() not in {"quit", "exit", "q"}:
        print("Agent:", run_agent(q)["answer"])
else:
    results = {"maths": run_agent("What is 17 * 43?"), "time": run_agent("What time is it right now?")}
    for name, r in results.items():
        print(f"{name}: {r['answer']}")
    save("step1.json", results)
