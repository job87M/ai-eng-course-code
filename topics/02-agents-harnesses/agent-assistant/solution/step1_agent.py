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
        response = client.responses.create(model=MODEL, input=items, tools=TOOL_SPECS)
        items += response.output
        calls = [i for i in response.output if i.type == "function_call"]
        if not calls:
            return {"answer": response.output_text, "calls": calls_made, "steps": step + 1}
        for call in calls:
            result = run_tool(call.name, call.arguments)
            print(f"  tool: {call.name}({call.arguments}) -> {result}")
            calls_made.append({"name": call.name, "result": result})
            items.append({"type": "function_call_output", "call_id": call.call_id, "output": result})
    return {"answer": "I could not finish in time.", "calls": calls_made, "steps": MAX_STEPS}


if "--chat" in sys.argv:
    while (q := input("You: ").strip()).lower() not in {"quit", "exit", "q"}:
        print("Agent:", run_agent(q)["answer"])
else:
    results = {"maths": run_agent("What is 17 * 43?"), "time": run_agent("What time is it right now?")}
    for name, r in results.items():
        print(f"{name}: {r['answer']}")
    save("step1.json", results)
