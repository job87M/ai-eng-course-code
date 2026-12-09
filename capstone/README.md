# Capstone: build a support-team helpdesk

This capstone has **two passes**:

1. **Manual build:** as you study Topics 1–4, write the helpdesk code yourself and run it after each small step. This is the learning pass. Do not use a coding agent to write this version for you.
2. **Agent rebuild:** after you finish the whole course, start again from a clean copy of the starter and direct a coding agent to rebuild the capstone. This is where you apply Topic 5 and compare the agent's work with your own.

The helpdesk answers questions from a small support knowledge base. It can also remember a short chat, use tools, and measure its answers. The first pass uses a free mock model so you can focus on the code. A real model is optional.

**Time:** several short sessions during Topics 1–4, plus a final rebuild after Topic 5. **First run cost:** free.

## What you will make

From the finished project folder, these commands will work:

```text
python -m helpdesk ask "When do password reset links expire?"
python -m helpdesk agent "What is 17 * 43?"
python -m helpdesk chat
python -m helpdesk eval --price-in 0.1 --price-out 0.4
```

`ask` answers from the support notes. `agent` can call a calculator or search tool. `chat` resends a short conversation history. `eval` measures answers, token use, time, and estimated cost.

## Before you begin

You need Python 3.11 or newer, Git, and the course folder extracted from `course1-code.zip`. The extracted `aCourses` folder should contain both `setup` and `course1-code`.

You do not need an API key, Ollama, or a coding agent for the manual build. The provided mock model is free and scripted. It helps you check that your code is connected correctly; it does not measure real model quality.

The commands below are for **Command Prompt inside VS Code**. In VS Code, choose **File → Open Folder** and open the extracted `aCourses` folder. Choose **Terminal → Select Default Profile → Command Prompt**, then choose **Terminal → New Terminal**. The terminal opens in the bottom panel. Check you opened the right folder:

```cmd
dir
```

You should see `setup` and `course1-code`. If you do not, use `cd` to move to the extracted `aCourses` folder before continuing.

## Part 1: Install the course tools

### 1. Check Python and Git

```cmd
py --version
git --version
```

Python must be 3.11 or newer. If `py` is not recognized, install Python 3.11 or newer and select the option to add Python to PATH. If Git is not recognized, install Git, then close and reopen the VS Code terminal.

### 2. Create and activate a private Python environment

Run these commands from `aCourses`:

```cmd
py -3.11 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r setup\requirements.txt
python setup\verify.py
```

When activation works, `(.venv)` appears at the start of the terminal prompt. The setup check may warn that API keys are missing; that is fine for the mock model. Keep this VS Code terminal open so the environment stays active. If you close it, open a new terminal at `aCourses` and run `call .venv\Scripts\activate.bat` again.

### 3. Copy the starter and make a Git checkpoint

Copy the starter to a new folder so the original course files stay clean:

```cmd
xcopy /E /I /H course1-code\capstone\starter "%USERPROFILE%\helpdesk"
cd /d "%USERPROFILE%\helpdesk"
git init
git add -A
git commit -m "Initial helpdesk"
```

If Git asks for your name or email, set them using the commands it prints, then repeat the commit. Check that the folder contains `helpdesk`, `data`, `tests`, and `pyproject.toml`:

```cmd
dir
```

### 4. Run the untouched starter

Turn on the mock model for this VS Code terminal and run the starter test:

```cmd
set LLM_MOCK=1
python -m pytest -q
```

**Expected:** `1 passed`. This confirms Python can load the provided model adapter. The helpdesk features are intentionally unfinished at this point.

## Part 2: Read the starter before writing code

Open the `helpdesk` folder in your editor. Read these files in this order:

1. `helpdesk/llm.py`: the provided model adapter. It reads settings and talks to either the mock model or a real model. **Do not edit it.**
2. `data/notes.md`: the support team's source information. Answers must be based on these notes.
3. `data/golden.jsonl`: example questions and expected answers for evaluation.
4. `tests/test_llm.py`: the starter test. You will add tests as you implement features.
5. `pyproject.toml`: basic Python project settings.

Keep the course solution folders closed while you make your first attempt. After you finish a step, you can compare your work with the reference solution if you are stuck or want to review another implementation.

## Part 3: Manual build, alongside Topics 1–4

You are the programmer for this pass. Use the topic reading and lab as a lesson, type the code into the named files yourself, and run the check before moving on. The notes below explain what each file should do and how to tell whether it works.

After each numbered step:

1. Save your files.
2. Run `python -m pytest -q` from the `helpdesk` folder.
3. Read the first error carefully if a test fails. Fix that error before starting the next step.
4. Review your own changes with `git status` and `git diff`.
5. When the step works, save a checkpoint:

   ```cmd
   git add -A
   git commit -m "Step N: short description"
   ```

### Step 1 — Topic 1: model answers and conversation memory

Read Topic 1 and complete Lab 1 first. Then write `helpdesk/answer.py` and `helpdesk/memory.py`.

In `answer.py`, define an `Answer` data model with three fields: `rationale`, `answer`, and `confidence`. Limit confidence to `high`, `medium`, or `low`. Write `answer_question(question, llm, chunks)` so it formats the supplied chunks as context, asks `llm` for JSON, validates the JSON as an `Answer`, and retries once if the response is invalid. If `chunks` is empty, return `I don't know.` without calling the model.

In `memory.py`, write `Conversation`. Its `ask(text)` method adds the new question to a message list, sends the list to `llm.chat`, stores the reply, and trims old messages so `history` never exceeds `max_messages`.

For now, pass a small list of strings as `chunks` when you try `answer_question`; retrieval comes in Step 3. Add tests for a valid answer, invalid JSON followed by a valid retry, no chunks (and therefore no model call), remembered conversation context, and trimmed history.

**Check your understanding:** the model does not keep the history. Which part of your Python code resends it?

### Step 2 — Topic 2: safe tools and an agent loop

Read Topic 2 and complete Lab 2A before this step. Write `helpdesk/tools.py` and `helpdesk/agent.py`.

In `tools.py`, implement a calculator that accepts only numbers, parentheses, and `+`, `-`, `*`, `/`. Follow the safe arithmetic approach from Lab 2A; do not use Python's `eval`. Make failures return a string that begins with `Error:`. Add `run_tool(name, arguments_json)` so it looks up a named tool, parses its arguments, runs it, and returns a readable error for unknown tools or malformed input.

In `agent.py`, write `run_agent(task, llm, max_steps=5)`. Each loop iteration sends the conversation and tool descriptions to the model. If the model requests a tool, run it, add the tool result to the message history, and call the model again. Stop when the model gives a final answer or the step limit is reached. At this stage, add only the calculator tool; the notes search tool comes in Step 3.

Add tests for `17 * 43`, a refused expression such as `9**9`, an unknown tool, malformed tool arguments, and the step limit.

**Check your understanding:** the model requests a tool, but which code actually runs the calculator?

### Step 3 — Topic 3: retrieval and evaluation

Read Topic 3 and complete Lab 3. Write `helpdesk/retrieval.py` and `helpdesk/evaluate.py`, then connect retrieval to `answer.py` and add the notes search tool to `tools.py`.

In `retrieval.py`, make `load_chunks()` read `data/notes.md` and return one string per paragraph. Make `retrieve(question, chunks)` rank chunks by relevant shared words and return the best ones first. Return an empty list when none are relevant. Keep the first version simple and explainable; it is a search exercise, not a production search engine.

Update the `ask` path to pass retrieved chunks to `answer_question`. Add a `search_notes` tool that calls the same retrieval function, so the agent and the direct answer path search the same notes.

In `evaluate.py`, load questions from `data/golden.jsonl`. For each question, measure the answer with retrieved context and a baseline with the question alone. Count correct answers, input and output tokens, elapsed time, and estimated cost using the prices passed to `evaluate`. Keep incorrect answers in the returned report so you can inspect them rather than relying on one score.

Add tests for a known question, an unrelated question, a no-context baseline, and the result fields. Run the evaluation with the mock model and remember that its scores and token counts are invented.

**Check your understanding:** if retrieval returns the wrong paragraph, is that a retrieval failure, an answer-generation failure, or both? Use one wrong example to explain.

### Step 4 — Topic 4: run locally and compare

Read Topic 4 and complete Lab 4. The provided `helpdesk/llm.py` already supports the settings, so do not rewrite the client. First use the mock mode to finish your code. Then, if your computer can run Ollama, install it and download a model:

```cmd
ollama pull llama3.2
ollama list
```

In VS Code, open a new terminal at the extracted `aCourses` folder, activate the course environment, move to your `helpdesk` folder, then remove mock mode:

```cmd
cd /d "<A COURSES FOLDER>"
call .venv\Scripts\activate.bat
cd /d "%USERPROFILE%\helpdesk"
set LLM_MOCK=
python -m helpdesk ask "When do password reset links expire?"
```

The model name and server URL can be set with `LLM_MODEL` and `LLM_BASE_URL`. For example, the default is Ollama at `http://localhost:11434/v1`. If you do not have suitable hardware or Ollama, skip the real-model run; the manual build and checker still work in mock mode.

Write down which model you used, whether the response followed the notes, how long it took, and what it cost (if hosted). Do not treat mock results as model measurements.

**Check your understanding:** what changed when you switched from mock mode to Ollama, and which parts of the helpdesk code stayed the same?

### Step 5 — Finish the command-line interface

Still using the mock mode, write `helpdesk/cli.py` and `helpdesk/__main__.py`. Add the four commands shown at the start of this guide: `ask`, `agent`, `chat`, and `eval`. The command-line layer should parse arguments and call the functions you already wrote; it should not repeat retrieval or model logic. Include global `--model` and `--base-url` options. Print the selected model on the first output line.

Try each command from the `helpdesk` folder:

```cmd
python -m helpdesk ask "When do password reset links expire?"
python -m helpdesk agent "What is 17 * 43?"
python -m helpdesk chat
python -m helpdesk eval --price-in 0.1 --price-out 0.4
```

The mock responses are scripted. Here, you are checking that each command connects to the right function and handles input, output, and errors.

## Part 4: Check the manual build

The checker is in the original course folder, not your copied `helpdesk` folder. From the `helpdesk` folder, replace `<A COURSES FOLDER>` with the full path to the extracted folder that contains `setup` and `course1-code`:

```cmd
python "<A COURSES FOLDER>\course1-code\capstone\check.py" .
```

For example:

```cmd
python "C:\Users\Sam\Documents\aCourses\course1-code\capstone\check.py" .
```

The checker uses the fake model and makes no API calls. Fix any `[FAIL]` items and run it again. It checks behavior and a minimum number of tests; it cannot judge your real-model measurements or your explanations.

## Part 5: After Topic 5 — rebuild with a coding agent

Do this only after you finish the full course, including Topic 5. The manual project is your reference. This second pass is for practicing the agent development lifecycle.

### 1. Make a clean second copy

In VS Code, open a terminal at the extracted `aCourses` folder. If this is a new terminal, activate the course environment again. Copy the untouched starter to a different directory. Do not copy your completed manual project; the point is to see what the agent can build from the same starting materials.

```cmd
cd /d "<A COURSES FOLDER>"
call .venv\Scripts\activate.bat
xcopy /E /I /H course1-code\capstone\starter "%USERPROFILE%\helpdesk-agent"
cd /d "%USERPROFILE%\helpdesk-agent"
git init
git add -A
git commit -m "Initial helpdesk agent rebuild"
```

In VS Code, choose **File → Open Folder** and open `%USERPROFILE%\helpdesk-agent`. Open a new integrated terminal, then activate the environment by running `cd /d "<A COURSES FOLDER>"`, `call .venv\Scripts\activate.bat`, and `cd /d "%USERPROFILE%\helpdesk-agent"`. Use the process from Topic 5: ask for a plan first, review the plan, work one phase at a time, run tests, read every diff, and commit working phases. Keep `helpdesk/llm.py` and `data/` unchanged.

Give the agent the exact interface list in Part 6 and ask it to implement the same behavior as your manual project. Ask it to explain each module and show the test output. Do not accept a claim that it is done without running the checker yourself.

After the rebuild, compare the two projects: which implementation is easier for you to explain, what did the agent do differently, and what did your tests or review catch?

## Part 6: Interface reference

The checker expects the following names and behavior. Use this list to verify both the manual implementation and the agent rebuild:

- `retrieval.py`: `load_chunks() -> list[str]`; `retrieve(question, chunks) -> list[str]`, best matches first and empty if none are relevant.
- `answer.py`: `Answer(rationale, answer, confidence)` with confidence `high`, `medium`, or `low`; `answer_question(question, llm, chunks) -> (Answer, chunks_used)`. No model call when nothing is retrieved; validate the response and retry once if invalid.
- `memory.py`: `Conversation(llm, max_messages=6)` with `ask(text) -> str` and bounded `history`.
- `tools.py`: `calculator(expression) -> str`, `run_tool(name, arguments_json) -> str`, and tool specs named `calculator` and `search_notes`. Failures return text beginning `Error:`.
- `agent.py`: `run_agent(task, llm, max_steps=5)` returns an answer, tool calls, and whether it stopped at the limit.
- `evaluate.py`: `load_golden()` and `evaluate(llm, golden, price_in=0.0, price_out=0.0) -> dict`; include `n`, `accuracy`, `baseline_accuracy`, `input_tokens`, `output_tokens`, `cost_per_1000`, `avg_seconds`, and `wrong`.
- `cli.py` and `__main__.py`: implement `ask`, `agent`, `chat`, and `eval`; the first output line names the model.
- The after-course agent rebuild also adds a short `AGENTS.md`, Ruff and strict mypy settings, `scripts/verify.py` (exit code 2 on failure), a `Stop` hook, `REVIEW.md`, `docs/MODEL_CHOICE.md`, and a one-page `FDE_BRIEF.md`.

## Reflection

1. Which code from Topic 1 handles stateless calls and structured answers?
2. Which part of the agent loop executes a requested tool?
3. Show a case where retrieval found the wrong notes or no notes. What did the program do?
4. What evidence would you need before trusting the confidence field?
5. What did you understand better after writing the code by hand? What did the coding agent rebuild help you notice?

## Cleanup and cost

Mock mode is free. Ollama runs on your computer. Hosted API calls may cost money. Never commit `.env` or API keys. To turn off mock mode in the current VS Code terminal, run `set LLM_MOCK=`.
