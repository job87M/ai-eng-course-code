# Lab 5: Ship a feature in a RAG app with a coding agent

**Time:** 60-90 minutes. **Cost:** free with OpenCode and a free model, or a little Claude usage. Builds on the retrieval app from `course-code/03_rag-assistant` and [Lab 3](../../03-model-selection-cost/rag-eval/LAB.md).
**Do first:** the [Topic 5 reading](../../../../course1/topics/05-coding-agents-adlc/README.md). The method (AGENTS.md, plan mode, phases, hooks, review) is explained there and in the [course1 lab](../../../../course1/topics/05-coding-agents-adlc/lab/LAB.md).

## Objective
Direct a coding agent to add a feature to `notesbot`, a small notes assistant, then harden and review it. `notesbot` ranks chunks by shared words and quotes the best one, so it needs no model, key or network.

## The feature (the agent writes it; these requirements are checked)
1. `filter_chunks(chunks, source=None)` in `notesbot/store.py`: keep one file's chunks; unknown source raises `ValueError`.
2. `answer_question(question, chunks, generate=..., source=None, min_score=1)`: use only that source; keep only chunks scoring at least `min_score`; if none, return `{"answer": "I don't know.", "sources": []}` **without calling `generate`**.
3. `python -m notesbot "..." --source support.md`; an unknown source exits with code 2.

## Setup
`pip install -r setup/requirements.txt` (from the `aCourses` folder), then copy `starter/` out of the course folder:

```
cp -r course1-code/topics/05-coding-agents-adlc/notes-assistant/starter ~/notesbot
cd ~/notesbot && git init && git add -A && git commit -m "Initial notesbot"
python -m pytest -q        # expected: 3 passed
```

## Steps
1. **`AGENTS.md`:** under 60 lines, with the commands, your rules and a link to `docs/architecture.md`. Commit.
2. **Plan mode:** ask for three phases (filter; unknown answers and `--source`; harden), each with a check you can run. No code yet.
3. **Phases 1 and 2:** one at a time. Read the diff, add tests (at least four new ones in total), commit as `Phase N: ...`, then `/clear`.
4. **Phase 3:** ruff and strict mypy in `pyproject.toml`; `scripts/verify.py` that runs ruff, mypy and pytest and exits 2 on failure; a Claude Code `Stop` hook running it (OpenCode: a rule in `AGENTS.md`). Prove it blocks on a failing test, then commit.
5. **Review:** write `REVIEW.md` with at least three real points about your diff, and fix one.

**If it fails:** an agent that weakens a test to pass has broken the rules; revert and say so. Hook never fires: check that `.claude/settings.json` is valid JSON and restart the agent.

The browser (MCP) step is left to the course1 lab, because `notesbot` has no web page.

## Challenge
Give `answer_question` a real `generate` function using Ollama. Which tests changed? Why should the answer be "none"?

## Verification
From this lab folder: `python check.py ~/notesbot` (reference: `python check.py solution`).

## Reflection
1. Why is "I don't know" a feature and not a failure?
2. Which review point would no test have caught?
3. What did the injected `generate` make possible?

## Cleanup and cost
Nothing is left running. Never commit API keys.
