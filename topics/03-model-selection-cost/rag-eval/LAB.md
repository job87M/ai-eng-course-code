# Lab 3: Evaluate a RAG assistant before you ship it

**Time:** 45-60 minutes. **Cost:** a few cents. Adapted from `course-code/03_rag-assistant`.
**Read first:** [Topic 3 overview](../../../../course1/topics/03-model-selection-cost/README.md).

## Objective
Pick the chunk size and the model on evidence: test retrieval, beat a closed-book baseline, price 1,000 questions and recommend.

**Changed from the original:** Chroma, Gradio and FastAPI are gone. The vector store is a short list in memory, so there is nothing new to install and you can read all of the retrieval code. Embeddings and chat no longer use Ollama (that is Topic 4).

## Setup
1. Finish [`setup/README.md`](../../../../setup/README.md), including `OPENAI_API_KEY` (embeddings) and `OPENROUTER_API_KEY` (answers).
2. In `starter/models.json`, replace the two placeholder models with real slugs and prices.
3. No keys? Set `LAB_MOCK=1`; the placeholders are fine, and the numbers are invented.

## Steps
1. **`rag.py`**: `chunk_text` and `retrieve`.
2. **`python step1_retrieval.py`** after its TODOs. *Expected:* a hit rate per chunk setting. Read one miss: was the answer split across chunks? *If it fails:* all zero means the `hits` TODO is unfinished.
3. **`python step2_models.py`** after its TODOs. *Expected:* each model closed book and with RAG. The private team rules should be unanswerable closed book. *If it fails:* `404` means a bad slug.

## Challenge
Add five questions whose answers are **not** in the notes. Does each model say it does not know, or invent something?

## Verification
From the lab folder: `python check.py starter`

## Reflection
1. Which failures were retrieval's fault and which the model's?
2. `must_contain` is a crude score. Give one wrong answer it would pass.
3. With 10 questions, how much does one question move accuracy?

## Cleanup and cost
Nothing is left running. Never commit `.env`.
