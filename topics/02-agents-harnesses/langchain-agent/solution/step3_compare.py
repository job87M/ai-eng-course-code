"""Step 3: one model call versus an agent, for a job that needs no tools."""
from langchain.agents import create_agent
from langchain_core.tools import tool

from common import get_chat_model, get_current_time, multiply, save, tokens_used

TASK = "In one sentence, what is an agent harness?"

model = get_chat_model()
single = tokens_used([model.invoke(TASK)])
agent = create_agent(model=model, tools=[tool(get_current_time), tool(multiply)])
via_agent = tokens_used(agent.invoke({"messages": [{"role": "user", "content": TASK}]})["messages"])
print(f"single call: {single} tokens | agent: {via_agent} tokens")

decision = (f"Use a single call here: it used {single} tokens against {via_agent} for the agent, "
            "which pays for tool descriptions it never needs. Use the agent when the steps depend on tool results.")
save("step3.json", {"single_tokens": single, "agent_tokens": via_agent, "decision": decision})
