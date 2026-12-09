# Lab 2A: The agent assistant, made safe

**Time:** 30-45 minutes. **Cost:** a few cents. Adapted from `course-code/04_agent-assistant`.
**Read first:** [Topic 2 overview](../../../../course1/topics/02-agents-harnesses/README.md).

## Objective
Build a two-tool agent (clock and calculator) by hand, then make the tools safe against bad requests.

## Setup
Finish [`setup/README.md`](../../../../setup/README.md). Work in `starter/`. No key? Set `LAB_MOCK=1`.

## Steps
1. **`tools.py`: a calculator without `eval`.** Do both TODOs. *Expected:* `17 * 43` gives `731`; anything that is not arithmetic gives a string starting `Error:`. *If it fails:* print `ast.dump(ast.parse("1+2*3", mode="eval"))` to see the tree.
2. **`step1_agent.py`: the loop.** Run `python step1_agent.py`. *Expected:* a `tool:` line for each question and `output/step1.json`. *If it fails:* `No tool output found` means you did not add `response.output` to `items` before the tool result. Then try `python step1_agent.py --chat`.
3. **Attack it.** Run `python step2_safety.py`. *Expected:* five `Error:` lines and no crash. `9**9**9` must be refused because power is not in `OPS`: it would hang your machine.

## Challenge
Add a third tool, `get_ticket(ticket_id)`, over a small JSON file of your own. What should happen for an unknown id?

## Verification
From the lab folder: `python check.py starter`

## Reflection
1. Why is a safe `calculator` better than a prompt saying "only send maths"?
2. Why does `run_tool` return errors as text instead of raising?
3. What would go wrong without `MAX_STEPS`?

## Cleanup and cost
Nothing is left running. Delete `output/` if you like. Never commit `.env`.
