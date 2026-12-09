# Setup (once, for all topics)

You need: Python 3.11+, a terminal, and an OpenAI API key.

## 1. Get an API key
1. Create an account at https://platform.openai.com and add a few dollars of credit (Topic 1 costs well under $1).
2. Create a key under *API keys*. Treat it like a password: never commit it or paste it into chat.

## 1b. OpenRouter key (from Topic 3)
Create an account at https://openrouter.ai, add a few dollars of credit and create a key. You can skip this until Topic 3.

## 1c. Ollama (from Topic 4)
Install Ollama from https://ollama.com so you can run models on your own machine. You can skip this until Topic 4.

## 1d. Git, Node.js and a coding agent (from Topic 5)
Topic 5 needs `git`, Node.js (for the browser step) and one coding agent: Claude Code, or OpenCode for the free route. You can skip this until Topic 5.

## 2. Create the environment
```
uv venv
uv pip install -r setup/requirements.txt
```
Without `uv`: `python -m venv .venv`, activate it, then `pip install -r setup/requirements.txt`.

Activate it: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (macOS/Linux).

## 3. Add your key
Copy `setup/.env.example` to `.env` in the repository root (the folder that holds `setup/`) and paste your keys. `.env` must stay out of git.

## 4. Verify
```
python setup/verify.py
```

## No key yet?
Set `LAB_MOCK=1` and the Topic 1 to 4 labs (Topic 5 uses a real coding agent, so it has no mock) run against a tiny fake model. It teaches the mechanics and lets `check.py` run, but the answers are scripted, so the real run is the one that counts.
