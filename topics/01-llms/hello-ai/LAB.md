# Lab 1: Hello, AI

**Time:** 30-45 minutes. **Cost:** a few cents. Adapted from `course-code/01_hello-ai`.
**Read first:** [Topic 1 overview](../../../../course1/topics/01-llms/README.md).

## Objective
Start from the original hello script (a greeting loaded from `.env`), then talk to a model: first call, memory, tokens and structured output.

**Changed from the original:** plain `print` replaces Rich, and the shared setup replaces the separate `uv` project, so there is nothing new to install.

## Setup
Finish [`setup/README.md`](../../../../setup/README.md). Work in `starter/`. Optional: add `GREETING=...` to `aCourses/.env`. No key? Set `LAB_MOCK=1` (answers and token counts are then invented).

## Steps
1. **`python step1_hello.py`** after the TODO. *Expected:* your greeting, then the model's reply. *If it fails:* `AuthenticationError` means the key in `.env` is wrong; `model_not_found` means you should set `OPENAI_MODEL` to a current model.
2. **`python step2_memory.py`** after the TODO. *Expected:* only the call with history knows the name. Then try `python step2_memory.py --chat`. *If it fails:* send the list `history`, not the latest message.
3. **`python step3_tokens.py`** after the TODO. *Expected:* the long word splits into several pieces; the API count is a little higher than yours.
4. **`python step4_structured.py`** after the TODO. *Expected:* a validated object with category `billing`. *If it fails:* field order matters; `rationale` is first.

## Challenge
In `--chat`, keep only the last six messages. When does the model forget your name?

## Verification
From the lab folder: `python check.py starter`

## Reflection
1. Where is the "memory", and what happens to the cost as a chat grows?
2. Why does the API count more tokens than you did?
3. Why ask for the rationale before the category?

## Cleanup and cost
Nothing is left running. Never commit `.env`.
