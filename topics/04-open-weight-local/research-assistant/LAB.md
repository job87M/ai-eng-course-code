# Lab 4: A research assistant that runs on your machine

**Time:** 45-60 minutes plus downloads. **Cost:** free. Adapted from `course-code/02_research-assistant`.
**Read first:** [Topic 4 overview](../../../../course1/topics/04-open-weight-local/README.md).

## Objective
Get validated, structured answers from a local model, then choose between two models on measured evidence.

## Setup
1. Finish [`setup/README.md`](../../../../setup/README.md) and install Ollama.
2. `ollama pull llama3.2` and `ollama pull llama3.1:8b`. Short of memory or have other models? Edit `starter/models.json` (`ollama list`, `ollama show <tag>`).
3. No Ollama? Set `LAB_MOCK=1` (results are invented).

**Switching servers is config only:** set `LOCAL_BASE_URL` and `LOCAL_API_KEY` in `.env` (for example LM Studio, or `https://openrouter.ai/api/v1` with a hosted model tag).

## Steps
1. **`python step1_fit.py`** after its TODO. Compare with `ollama ps` while a model is loaded.
2. **`assistant.py`**: finish `ResearchAnswer` and the validate-and-retry TODO, then `python assistant.py "What is the capital of France?"`. *Expected:* four fields of JSON. *If it fails:* `Connection refused` means Ollama is not running.
3. **`python step2_evaluate.py`** after its TODOs. *Expected:* validity, accuracy and seconds for each model. The first call is slow while the model loads.

## Challenge
Does `confidence` mean anything? Add hard or unanswerable questions and compare accuracy when it says `high` and when it says `low`.

## Verification
From the lab folder: `python check.py starter`

## Reflection
1. Which is the bigger risk here: invalid JSON, or valid JSON with a wrong answer?
2. What does the retry cost you in time?
3. For private customer data, what accuracy gap would you accept to stay local?

## Cleanup and cost
Ollama unloads idle models. `ollama rm <tag>` frees disk. Never commit `.env`.
