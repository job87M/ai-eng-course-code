"""Step 2: the same kind of tools, with the framework running the loop."""
from langchain.agents import create_agent
from langchain_core.tools import tool

from common import get_chat_model, get_current_time, multiply, save, tokens_used

# TODO: wrap both functions with tool(...) and build the agent with create_agent(model=..., tools=...)
agent = None
if agent is None:
    raise SystemExit("TODO: build the agent in step2_agent.py")

results = {}
for key, task in {"maths": "What is 17 times 43?", "time": "What time is it?"}.items():
    messages = agent.invoke({"messages": [{"role": "user", "content": task}]})["messages"]
    calls = [c["name"] for m in messages for c in (getattr(m, "tool_calls", None) or [])]
    results[key] = {"calls": calls, "answer": messages[-1].text, "total_tokens": tokens_used(messages)}
    print(key, results[key])
save("step2.json", results)
