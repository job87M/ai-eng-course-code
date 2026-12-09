# Lab 2B: The same ideas in LangChain

**Time:** 20-30 minutes. **Cost:** a few cents. Adapted from `course-code/05_langchain-appendix`.
**Do first:** [Lab 2A](../agent-assistant/LAB.md).

The original used `create_tool_calling_agent` and `AgentExecutor` from `langchain-classic`. This version uses `create_agent`, the form Topic 2 teaches, and a `multiply` tool in place of the `eval` calculator.

| By hand (Lab 2A) | LangChain |
|---|---|
| client and message list | chat model and `ChatPromptTemplate` |
| your `for` loop and `run_tool` | `create_agent` |
| hand-written tool JSON | `tool(function)`, built from type hints and docstring |

## Setup
Finish [`setup/README.md`](../../../../setup/README.md). Work in `starter/`. No key? Set `LAB_MOCK=1` (token counts are then invented).

## Steps
1. `python step1_chain.py` after the TODO. *Expected:* one answer, `output/step1.json`.
2. `python step2_agent.py` after the TODO. *Expected:* `multiply` and `get_current_time` are called; the maths answer is 731. *If it fails:* a missing docstring stops `tool(...)` from building the tool.
3. `python step3_compare.py`, then write the decision. *Expected:* the agent uses more tokens for the same question. *If it fails:* quote the exact numbers printed on this run.

## Challenge
Add your safe `calculator` from Lab 2A as a tool. What did the framework do with its errors?

## Verification
From the lab folder: `python check.py starter`

## Reflection
1. What did the framework take over, and what can you no longer see?
2. When is a chain better than an agent?
3. Which of your Lab 2A safety rules does the framework not give you for free?

## Cleanup and cost
Nothing is left running. Never commit `.env`.
