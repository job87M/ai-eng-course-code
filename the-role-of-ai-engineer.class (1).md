<!-- classroom-class v1 -->
# The Role of AI Engineer
price: 1000
<!-- description -->
A hands-on course for novices, taught back to front: set up your computer, use the finished capstone, then learn the five topics that explain it, then build it from scratch.
<!-- /description -->

## Module: Before you start: set up your computer
<!-- description -->
Install everything you need, step by step, before the first live session. No experience assumed.
<!-- /description -->
objectives:
- Install VS Code, Git, Python, Ollama, Node.js and a coding agent.
- Move around in a terminal.
- Get the course files and create a virtual environment.
- Add API keys safely, or run in mock mode.
- Verify that the setup works.
<!-- body -->
## What you need

Do this module **before the first live session**. Allow 1-2 hours, mostly waiting for downloads. Work through the steps in order and run each check before moving on.

**Your computer:** Windows, macOS or Linux, with at least 8 GB of memory (16 GB is better for the local models) and about 15 GB of free disk. You need permission to install software.

**What you should know already:** a little Python (functions, dictionaries, classes). You do not need to have used a terminal, Git or an AI model.

| Install | What it is for | First needed |
|---------|----------------|--------------|
| VS Code | Writing and reading code | Capstone tour |
| Git (with Git Bash on Windows) | Saving versions of your work, getting the course files | Capstone tour |
| Python 3.11 or newer | Running everything | Capstone tour |
| The course files and packages | The labs | Capstone tour |
| OpenAI and OpenRouter keys | Calling hosted models | Topics 1-3 |
| Ollama | Running models on your computer | Topic 4 |
| Node.js | Tools used with coding agents | Topic 5 |
| A coding agent | Building with AI | Topic 5 |

<!-- /body -->
<!-- quiz -->
1. You open a new terminal and get ModuleNotFoundError. What is the likely cause?
   - [x] The virtual environment is not switched on
   - [ ] Your API key is wrong
   - [ ] Git is not configured
   - [ ] Ollama is not running
2. Where do your API keys go?
   - [ ] Directly in the Python files
   - [x] In the .env file, which Git ignores
   - [ ] In the help chat
   - [ ] In README.md
3. You have no API key yet. How can you still do Labs 1 to 4?
   - [ ] You cannot
   - [ ] Use a classmate’s key
   - [x] Add LAB_MOCK=1 to .env and use the fake model
   - [ ] Delete the .env.example file
4. What does Ollama do?
   - [ ] Edits your code
   - [ ] Stores versions of your files
   - [ ] Installs Python packages
   - [x] Runs models on your own computer
<!-- /quiz -->

### Section: Prerequisite
starts: 2026-12-04T16:00:00.000Z
ends: 2026-12-04T17:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
part-title: Install VScode
<!-- body -->

## Step 1: Install VS Code

1. Download it from https://code.visualstudio.com and run the installer. Accept the defaults.
2. Open VS Code, click the **Extensions** icon (four squares on the left) and install **Python** (by Microsoft).

**Check:** VS Code opens and the Python extension shows as installed.


<!-- /body -->

#### Part: Install Git
<!-- body -->
## Step 2: Install Git

**Windows:** download from https://git-scm.com/downloads and accept the defaults. This also installs **Git Bash**, the terminal this course uses. Or run `winget install Git.Git` in PowerShell.

**macOS:** run `xcode-select --install` in Terminal.

**Linux (Ubuntu or Debian):** `sudo apt update && sudo apt install git`

Now tell Git who you are (use your own name and email):

```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

**Check:** `git --version` prints a version.


<!-- /body -->

#### Part: Learn your terminal
<!-- body -->
## Step 3: Learn your terminal

A **terminal** is where you type commands. In VS Code open it with **Terminal → New Terminal**.

**Windows only:** make Git Bash the default, so the commands in this course work as written. Press `Ctrl+Shift+P`, choose **Terminal: Select Default Profile**, pick **Git Bash**, then close the terminal and open a new one.

| Command | What it does |
|---------|--------------|
| `pwd` | Show which folder you are in |
| `ls` | List the files in it |
| `cd name` | Go into a folder |
| `cd ..` | Go up one folder |
| `cd ~` | Go to your home folder |
| `mkdir name` | Make a folder |
| `Ctrl+C` | Stop a running program |

Press the up arrow to bring back an earlier command.

**Check:** `cd ~` then `pwd` prints your home folder.


<!-- /body -->

#### Part: Install Python
<!-- body -->
## Step 4: Install Python

**Windows:** download Python 3.12 or newer from https://www.python.org/downloads/. In the first screen of the installer, **tick "Add python.exe to PATH"**, then install.

**macOS:** use the installer from https://www.python.org/downloads/.

**Linux (Ubuntu or Debian):** `sudo apt install python3 python3-venv python3-pip`

Close the terminal and open a new one.

**Check:** `python --version` (on macOS and Linux, `python3 --version`) shows 3.11 or higher.

**If it fails.** "Command not found" or a Microsoft Store window on Windows means Python is not on your PATH: run the installer again and tick the box.

<!-- /body -->

#### Part: Get Course Files
<!-- body -->

## Step 5: Get the course files

In the terminal:

```
cd ~
git clone https://github.com/job87M/aCourses.git
cd aCourses
code .
```

If cloning is refused, ask your instructor for access or for a zip of the folder, and unzip it to your home folder. `code .` opens the folder in VS Code.

**Check:** `ls` shows `course1`, `course1-code` and `setup`.


<!-- /body -->

#### Part: Create Virtual Environment
<!-- body -->
## Step 6: Create a virtual environment

A **virtual environment** is a private set of Python packages for this course, so it cannot break anything else on your computer. From the `aCourses` folder:

```
python -m venv .venv
```

(On macOS and Linux use `python3 -m venv .venv`.) Then switch it on:

| Your terminal | Command |
|---------------|---------|
| Git Bash on Windows | `source .venv/Scripts/activate` |
| macOS or Linux | `source .venv/bin/activate` |
| PowerShell | `.venv\Scripts\Activate.ps1` |

Now install the packages:

```
python -m pip install -r setup/requirements.txt
```

**Check:** your prompt starts with `(.venv)`.

**Important:** switch the environment on again **every time you open a new terminal**. A `ModuleNotFoundError` almost always means you forgot.
<!-- /body -->

#### Part: Get API Keys
<!-- body -->
## Step 7: Get your API keys

An **API key** lets your code use a hosted model, and it costs money from your credit. The labs cost little; a few dollars is plenty.

1. **OpenAI:** create an account at https://platform.openai.com, add credit, then create a key under *API keys*.
2. **OpenRouter** (Topic 3): create an account at https://openrouter.ai, add credit and create a key.

Treat a key like a password: never paste it into chat, a screenshot or a file you share. Set a spending limit if the site offers one.

Copy the template into the `aCourses` folder and edit it:

```
cp setup/.env.example .env
code .env
```

Put your keys after `OPENAI_API_KEY=` and `OPENROUTER_API_KEY=`, with no spaces or quotes, and save. Git is set to ignore `.env`; keep it that way.

**No key yet?** Add the line `LAB_MOCK=1` to `.env`. Labs 1-4 then use a fake model: free, but the answers are scripted. Remove the line to use real models. The capstone uses its own switch, `LLM_MOCK=1`.


<!-- /body -->

#### Part: Install Ollama
<!-- body -->
## Step 8: Install Ollama

Ollama runs AI models on your own computer, with no key and no charge.

1. Download it from https://ollama.com/download and install it.
2. In a new terminal, download the two models the course uses (about 7 GB in total):

```
ollama pull llama3.2
ollama pull llama3.1:8b
```

**Check:** `ollama list` shows both, and `ollama run llama3.2 "Say hello"` replies.

**Short of memory or disk?** Pull only `llama3.2`; in Topic 4 you will edit `models.json` to match what you have.


<!-- /body -->

#### Part: Install Node.js
<!-- body -->
## Step 9: Install Node.js

Download the **LTS** version from https://nodejs.org and install it with the defaults.

**Check:** in a new terminal, `node --version` and `npm --version` both print a version.


<!-- /body -->

#### Part: Installing Coding Agent
<!-- body -->
## Step 10: Install a coding agent

You need **one** of these for Topic 5 and the capstone:

- **Claude Code** (needs a paid Claude subscription or API credit): follow the install steps at https://docs.claude.com, then run `claude` in a folder to sign in.
- **OpenCode** (has a free route): follow https://opencode.ai. Free model offers change, so check what is free today.

**Check:** `claude --version` or `opencode --version` prints a version.


<!-- /body -->

#### Part: Final Checks
<!-- body -->
## Final check

From the `aCourses` folder, with the environment switched on:

```
python setup/verify.py
python -m pytest --version
ruff --version
```

**Expected:** `[ok]` lines and `Setup looks good.`, then two version numbers. A `[warn]` about a missing key is fine if you are using `LAB_MOCK=1`.

The capstone's optional web GUI needs one more package, installed when you get there: `pip install "gradio>=6,<7"`.

## If you get stuck

Post in the module's help chat with: your operating system, the exact command you ran, and the full error message as text. **Remove any API key first.**
<!-- /body -->

## Module: Start with the end: your capstone
<!-- description -->
See the finished service first. Every later topic explains one part of it.
<!-- /description -->
objectives:
- Use the finished helpdesk and say what each command does.
- Trace one question from the command line to the answer.
- Match each file you will write to the topic that explains it.
- Name one way the service can fail even when its test score is perfect.
<!-- body -->
You will build `helpdesk`, a command-line assistant that answers a support team's questions from its own notes. We start here on purpose: see the whole thing, then learn each part, then build it from scratch.

You are not expected to understand the code yet.
<!-- /body -->
<!-- quiz -->
1. In the helpdesk, who actually runs the calculator?
   - [x] Your code, after the model asks for it
   - [ ] The model, inside its own weights
   - [ ] The model provider’s server
   - [ ] The user, by hand
2. The question has nothing to do with the team notes. What should the helpdesk do?
   - [ ] Ask the model to guess
   - [x] Say "I don't know" without calling the model
   - [ ] Send all the notes and hope
   - [ ] Crash with an error
3. Why score the questions without the notes too?
   - [ ] To make the run slower
   - [ ] Because the model needs warming up
   - [x] To have a baseline that shows whether retrieval helps
   - [ ] To save tokens
4. You want to switch from a local model to a hosted one. What changes?
   - [x] Settings: the base URL, key and model name
   - [ ] Every module that calls the model
   - [ ] The test questions
   - [ ] The programming language
5. A model scores 8 out of 8 on the test set. What do you know?
   - [ ] It is ready for any question
   - [ ] Its agent will use tools correctly
   - [ ] It will never invent an answer
   - [x] Only that it passed those questions with that scorer
<!-- /quiz -->

### Section: Lecture: The capstone tour
starts: 2026-12-09T19:00:00.000Z
ends: 2026-12-09T20:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
What you will build, and where each topic lives in it.
<!-- /description -->
part-title: One question, start to finish
<!-- body -->
## One question, start to finish

Run `python -m helpdesk ask "When do password reset links expire?"` and this happens:

```
your question
  -> settings: which model, which server        (Topic 4)
  -> retrieval: find the relevant team notes     (Topic 3)
       nothing relevant? say "I don't know"      (Topic 5)
  -> model call with the notes as context        (Topic 1)
  -> validate the JSON, retry once if wrong      (Topics 1 and 4)
  -> answer, confidence, notes used
```

## The files you will write, and the idea behind each

| File | What it does | Key idea | Topic |
|------|--------------|----------|-------|
| `memory.py` | Chat that remembers | The model is stateless: you resend history, and trim it | 1 |
| `answer.py` | A structured answer | Rationale first, then answer; validate it | 1, 4 |
| `tools.py` | Calculator and note search | The model asks; **your code** runs the tool | 2 |
| `agent.py` | The tool loop | Agent = model + tools in a loop, with a step limit | 2 |
| `retrieval.py` | Finds notes | The model can only use what is in its context | 3 |
| `evaluate.py` | Scores and prices | Golden set, baseline, cost per 1,000 | 3 |
| `llm.py` (given) | The one door to a model | Hosted or local is a setting | 4 |
| `AGENTS.md`, `scripts/verify.py` | Rules and a gate | Harness, harden, and a human reviews | 5 |

## Five key points in five snippets

You do not need to understand these yet. Recognise them when their topic arrives.


<!-- /body -->

#### Part: Topic 1: memory is a list you send again
<!-- body -->
**Topic 1: memory is a list you send again.**

```python
history.append({"role": "user", "content": text})
reply = llm.chat([system, *history]).text
history.append({"role": "assistant", "content": reply})
del history[:-6]  # the budget
```

<!-- /body -->

#### Part: Topic 2: the loop
<!-- body -->

**Topic 2: the loop.**

```python
for step in range(max_steps):
    reply = llm.chat(messages, tools=TOOL_SPECS)
    if not reply.tool_calls:
        return reply.text          # done
    ...                            # run each tool yourself, append the result, go round again
```

<!-- /body -->

#### Part: Topic 3: beat a baseline
<!-- body -->
**Topic 3: beat a baseline.** 

Ask every golden question with no notes, then with notes. If notes do not help, your retrieval is not earning its place.


<!-- /body -->

#### Part: Topic 4: one code path, any server
<!-- body -->
**Topic 4: one code path, any server.**

```
python -m helpdesk --model llama3.2 ask "..."
python -m helpdesk --base-url openai --model <hosted model> ask "..."
```

<!-- /body -->

#### Part: Topic 5: Human in the loop
<!-- body -->

**Topic 5: the agent that writes your code cannot finish while checks fail.** `scripts/verify.py` runs lint, types and tests, and exits with code 2 if any fail.

## What really happened when we ran it

Running the reference on local models showed that **passing the test set is not the same as working**:

- Both models scored 8 out of 8.
- `llama3.2` wrote its calculator call as plain text, so no tool ran.
- `llama3.1:8b` looked up the notes, then gave general advice instead of stating the team's rule.

Keep both in mind. By the last module you should be able to say what you would add to catch them.


<!-- /body -->

#### Part: The Route
<!-- body -->
## The route

| Module | You learn | You can then build |
|--------|-----------|--------------------|
| 3 LLMs | Calls, memory, tokens, structured output | `memory.py`, `Answer` |
| 4 Agents | Tools, loops, safety | `tools.py`, `agent.py` |
| 5 Model selection | Tests, baselines, cost | `retrieval.py`, `evaluate.py` |
| 6 Local models | Memory sizing, validate and retry | `answer.py`, `cli.py` |
| 7 Coding agents | Plans, phases, gates, review | the harness around all of it |
| 8 Build it | Everything | `helpdesk`, from an empty starter |
<!-- /body -->

### Section: Lab: Take it for a spin
starts: 2026-12-12T19:00:00.000Z
ends: 2026-12-12T20:30:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Use the finished service before you learn how it works.
<!-- /description -->
<!-- body -->
**Time:** 45-60 minutes. **Cost:** free. No API key needed.

Today you **use** the finished service. Do not read its source yet: you will write your own in the last module.

## Setup

Finish the **Before you start** module first. Open the `aCourses` folder in VS Code, open a terminal and switch on the virtual environment (`source .venv/Scripts/activate` in Git Bash, `source .venv/bin/activate` on macOS or Linux).

## Step 1: build a demo copy

In Git Bash, macOS or Linux:

```
cd course1-code/capstone
python solution/build_reference.py ~/helpdesk-demo
cd ~/helpdesk-demo
export LLM_MOCK=1
```

In PowerShell use `$HOME\helpdesk-demo` for the folder and `$env:LLM_MOCK="1"`.

`LLM_MOCK=1` is a scripted fake model: free and repeatable, but not intelligent.

## Step 2: try each command, and predict first

Before each one, write down which topic you think it uses.

```
python -m helpdesk ask "When do password reset links expire?"
python -m helpdesk ask "zebra migration"
python -m helpdesk agent "What is 17 * 43?"
python -m helpdesk eval --price-in 0.1 --price-out 0.4
python -m helpdesk chat
```

In `chat`, say your name, then ask for it. Type `quit` to leave.

**Expected.** The first answer mentions 30 minutes. The second is "I don't know." and no model is called. The agent shows a calculator call and 731. `eval` beats its closed-book baseline.

## Step 3: break it

- Ask about a rule using different words from the notes in `data/notes.md`. Does retrieval find it?
- Add a line to the notes and ask about it. Did you have to change any code?

## Step 4 (if you have Ollama): use a real model

Unset `LLM_MOCK` (`unset LLM_MOCK`, or PowerShell `Remove-Item Env:LLM_MOCK`) and run the same commands with `llama3.2`. Compare the answers and the speed.

## Write down

Three things you do not understand yet. Bring them to the module that covers them.
<!-- /body -->

## Module: Topic 1: LLMs: the model behind your helpdesk
<!-- description -->
In the capstone: memory.py and the structured Answer.
<!-- /description -->
objectives:
- Show that a model call is stateless, and give a chat memory by resending history.
- Count tokens and compare your count with what the API bills.
- Get a validated, typed answer with a Pydantic class, rationale first.
- Name the three layers (model, platform, product) and the six tricks behind a chat assistant.
- Say how your `memory.py` will remember a name, and when it will forget it.
<!-- body -->
## Where this fits in your capstone

In the capstone: `memory.py` and the structured `Answer`.

- **`memory.py`** is the stateless-call idea turned into a class: append, send everything, trim.
- **`answer.py`** is structured output: `rationale`, then `answer`, then `confidence`.
- **Tokens** are what `evaluate.py` counts and prices.

The **lecture** covers the concepts; the **lab** gives you the code habit you will reuse in the capstone.
<!-- /body -->
<!-- quiz -->
1. Which layer is Claude Code: model, platform or product?
   - [ ] Dataset
   - [ ] Model
   - [ ] Platform
   - [x] Product
2. You call the API twice, and the second call asks "What did I just say?" Why does it fail?
   - [x] The model is stateless: the first call is not in the second call’s input
   - [ ] The context window was exceeded
   - [ ] The API caches only one request per minute
   - [ ] The temperature was too high
3. Your prompt is 3,000 tokens and the context window is 4,000. What limits the answer?
   - [x] Input plus output share the window, so about 1,000 tokens remain
   - [ ] The model refuses prompts above 2,000 tokens
   - [ ] Only the number of requests per day
   - [ ] Nothing; output has its own separate window
4. Why can resending conversation history get expensive?
   - [ ] The model slows down but the price stays flat
   - [ ] Output tokens cost more when history is long
   - [ ] History is stored and billed monthly
   - [x] Input tokens are billed on every call, and history grows each turn
5. Why declare `rationale` before `category` in a structured-output class?
   - [ ] Fields declared later are ignored
   - [ ] Pydantic requires alphabetical order
   - [ ] It makes responses shorter
   - [x] The model reasons first, then decides, so the label can use the reasoning
<!-- /quiz -->

### Section: Lecture: LLMs
starts: 2026-12-16T19:00:00.000Z
ends: 2026-12-16T20:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Concepts for Topic 1, tied to the capstone.
<!-- /description -->
part-title: Where this fits in your capstone
<!-- body -->
## Where this fits in your capstone

In the capstone: `memory.py` and the structured `Answer`.

- **`memory.py`** is the stateless-call idea turned into a class: append, send everything, trim.
- **`answer.py`** is structured output: `rationale`, then `answer`, then `confidence`.
- **Tokens** are what `evaluate.py` counts and prices.

## Key concepts

### Three layers: model, platform, product

**Definition.** The word "ChatGPT" hides three different things.

| Layer | What it is | Examples |
|-------|-----------|----------|
| **Model** | The trained neural network: weights that turn text into more text. | GPT, Claude |
| **Platform** | The service that hosts models and gives you an API, billing and limits. | OpenAI API, OpenRouter, Amazon Bedrock |
| **Product** | An app built on a model that adds a UI, memory, tools and rules. | ChatGPT, Claude Code |

**Analogy.** Model = engine, platform = the fuel station and road network, product = the car you drive.

**Example.** The same model can be reached through different platforms. OpenRouter and Bedrock both serve models from several labs, each at its own price and speed. A product like Claude Code is a *harness* around a model, which is the main idea of Topic 2.

**Common mistake.** Saying "the model can browse the web" or "the model remembers me". Usually the *product* does that, using the model plus extra code. When something works in the product but not in your API call, the missing piece is often the layer you did not build.


<!-- /body -->

#### Part: Six tricks from GPT to ChatGPT
<!-- body -->
### Six tricks from GPT to ChatGPT

A raw model only continues text. Six ideas, stacked, turn it into the assistant you know.

**Trick 1: Autoregression.** *Definition:* the model predicts the next token, appends it, and repeats, so a whole reply is thousands of tiny predictions. *Analogy:* phone autocomplete, applied to its own output. *Mistake:* thinking the model "has the answer and types it out". It builds the answer as it goes, which is why order matters.

**Trick 2: Chat.** *Definition:* train the model on conversations, written as a list of messages with roles (`system`/instructions, `user`, `assistant`). The model learns to continue as the assistant. *Analogy:* a script with speaker labels; the model plays one character. *Mistake:* believing roles are separate "agents". It is one text stream with labels.

**Trick 3: Reasoning.** *Definition:* train the model to write out intermediate steps before the final answer. The extra tokens are thinking space, so hard problems improve. Many APIs expose a "reasoning effort" setting. *Analogy:* showing your work on a maths test. *Mistake:* using maximum reasoning for everything. It costs time and tokens, and on easy tasks it often does not help (Topic 3 measures this).

**Trick 4: The illusion of memory.** *Definition:* the model is **stateless**. Each call starts fresh. What feels like memory is your program sending the whole conversation again. *Analogy:* a colleague with amnesia who is handed the meeting notes before every question. *Mistake:* assuming the API "remembers" earlier calls. You prove otherwise in Lab 1.

**Trick 5: Context.** *Definition:* everything the model sees in one call (instructions, history, documents you paste in) is its **context**. It can only use what is in there, and there is a size limit. *Analogy:* a desk of fixed size; anything not on the desk does not exist for the model. *Mistake:* expecting it to know your private data or last week's chat. Put it in the context or it is not there.

**Trick 6: Tools.** *Definition:* let the model emit a structured request ("call `get_weather` with `city=Paris`"). Your code runs the tool and sends the result back in. *Analogy:* a manager who can only talk, handing tasks to staff who do things. *Mistake:* thinking the model executes code or searches. Your code does. Tools are the doorway to Topic 2.

```
text predictor  -> + chat format -> + reasoning -> + resend history -> + context -> + tools
 (autoregression)    (assistant)    (thinks first)   (looks like memory)  (what it sees)  (can act)
```
<!-- /body -->

#### Part: Stateless calls
<!-- body -->
### Stateless calls

**Definition.** A request contains everything the model will use. The server keeps no conversation for you.

```python
# Call 1
client.responses.create(model=MODEL, input="Hi! My name is Ada.")
# Call 2: a different, unrelated request
client.responses.create(model=MODEL, input="What is my name?")   # -> "I don't know"

# To give it memory, resend the history:
client.responses.create(model=MODEL, input=[
    {"role": "user", "content": "Hi! My name is Ada."},
    {"role": "assistant", "content": "Nice to meet you, Ada!"},
    {"role": "user", "content": "What is my name?"},
])                                                                # -> "Ada"
```

**Analogy.** Every call is a new phone call to someone who forgets you the moment you hang up.

**Consequences.** Longer chats get slower and costlier because each turn resends everything. Memory in a product (like "remember my preferences") is stored text that the product puts back into the context.

**Common mistake.** Treating memory as free. Input tokens are billed every call, and the history is input.

> Note: some platforms offer server-side conversation storage as a convenience. Even then, the model sees the stored history as input, and you are billed for it.


<!-- /body -->

#### Part: Tokens and the context window
<!-- body -->
### Tokens and the context window

**Token.** A chunk of text, often a few letters. Common words are one token; rare words split into pieces (`antidisestablishmentarianism` becomes about 6 with a common encoding). A rough rule for English: 1 token is about 4 characters, or 3/4 of a word.

**Context window.** The maximum number of tokens in one call, **input plus output together**. If your input uses 90% of it, the model has little room to answer.

**Why you care.** Tokens are the unit of billing, speed and limits.

```python
import tiktoken
enc = tiktoken.get_encoding("o200k_base")
len(enc.encode("Hello, world!"))   # 4
```

`tiktoken` gives you an estimate before you call. The API's `response.usage.input_tokens` is the bill. They differ by a few tokens because the API adds message framing, and a different model may use a different tokenizer, so treat your own count as an estimate.

**Analogy.** Tokens are words on a fixed-size page: the page is the context window, and your question plus the answer must both fit.

**Common mistake.** Forgetting the output counts. A long answer plus a long document can overflow the window.


<!-- /body -->

#### Part: Structured outputs
<!-- body -->
### Structured outputs

**Definition.** Instead of free text you can't parse reliably, you hand the API a schema (a Pydantic class) and it returns data matching it.

```python
from typing import Literal
from pydantic import BaseModel

class Ticket(BaseModel):
    rationale: str
    category: Literal["billing", "account_access", "bug", "feature_request"]

r = client.responses.parse(
    model=MODEL,
    instructions="Classify the support ticket.",
    input="I was charged twice this month.",
    text_format=Ticket,
)
r.output_parsed.category    # "billing"   (a real Python object)
```

**Why rationale first.** Because of autoregression, the model writes fields in the order you declare them. With `rationale` first, it writes its reasoning, *then* the label, so the label can use the reasoning. With `category` first, it commits to an answer and then explains what it already decided, which is justification rather than reasoning. On easy examples the difference is small; on ambiguous ones it can matter. Measure it on your own examples. Treat a tiny sample as a hint, not proof.

**Analogy.** A form where "show your working" comes above "final answer" versus below it.

**Common mistakes.** Declaring the answer first. Letting the type be a free `str` when only four values are valid (use `Literal` or an `Enum`). Trusting the result without any checks: the shape is guaranteed, the correctness is not.


<!-- /body -->

#### Part: Reading the METR time horizon
<!-- body -->
### Reading the METR time horizon

**What it is.** METR is an independent research group. Its **time horizon** is the length of a software task, measured in how long a skilled human takes, that a model completes successfully **50% of the time**. "A 2-hour horizon" means: on tasks that take a human about 2 hours, the model succeeds about half the time.

**Why it is useful.** It turns benchmark scores into something you can reason about (hours of work) and shows a trend. METR's Time Horizon 1.1 update (January 2026) reported the horizon doubling about every 131 days since 2023, versus about 7 months in their first 2025 paper. Check [metr.org/time-horizons](https://metr.org/time-horizons/) for the current chart.

**How not to misread it.**
- 50% success is not reliable. For a task you will rely on, you want far higher success, which is a shorter horizon (METR also reports an 80% horizon).
- Tasks are mostly software, machine learning and cybersecurity. It does not tell you about your customer's workflow.
- It is a measurement on a task suite, not a promise. Test on your own task (Topic 3).

**Analogy.** A runner's 50%-of-the-time distance: useful for comparing runners, not for deciding who you trust to carry a package.

## Worked example: a support-ticket triage call

Goal: label an incoming ticket, cheaply and in a form code can use. Walk-through at small scale:

1. **Pick the layer.** Model: a small, cheap general-purpose model (default `gpt-6-luna` at the time of writing). Platform: OpenAI API. Product: our own script.
2. **Define the schema.** The `Ticket` class above, `rationale` first.
3. **Call once.** `client.responses.parse(...)`. Expected shape (words will differ):

   ```
   rationale: "The customer says they were charged twice, which is a payment problem."
   category:  "billing"
   ```
4. **Check usage.** `response.usage.input_tokens` is a few dozen; that is your cost driver, not the answer.
5. **Add memory only if needed.** Classification is one-shot, so we send no history. A chatbot would resend it every turn.
6. **Verify.** Run it over 12 labelled tickets and compute accuracy. Never ship a prompt you have not scored.


<!-- /body -->

#### Part: Glossary
<!-- body -->
## Glossary

| Term | Meaning |
|------|---------|
| LLM | Large language model: a neural network that predicts the next token. |
| Token | A chunk of text, a few characters long, the unit models read, write and bill by. |
| Context window | Max tokens (input plus output) in one call. |
| Autoregression | Generating one token at a time, each based on all earlier ones. |
| Stateless | The server keeps nothing between calls. |
| System / instructions | Text that sets the assistant's role and rules. |
| Reasoning | Extra "thinking" tokens written before the final answer. |
| Platform | A service that hosts models behind an API (OpenAI, OpenRouter, Bedrock). |
| Product | An app built on a model (ChatGPT, Claude Code). |
| Structured output | A reply forced to match a schema. |
| Pydantic | A Python library for typed, validated data classes. |
| Time horizon | Task length (in human time) a model completes 50% of the time. |


<!-- /body -->

#### Part: Quick check
<!-- body -->
## Quick check

1. Which layer is Claude Code: model, platform or product? *(Product. It is a harness around a model.)*
2. You call the API twice; the second call asks "What did I just say?" Why does it fail? *(Stateless: the first call is not in the second call's input.)*
3. Your prompt is 3,000 tokens and the window is 4,000. What limits the answer? *(Input plus output share the window, so about 1,000 tokens remain.)*
4. Why can resending history get expensive? *(Input tokens are billed on every call, and history grows each turn.)*
5. Why declare `rationale` before `category`? *(Autoregression: the model reasons first and then decides, so the label can use the reasoning.)*
6. A model has a 4-hour 50% time horizon. Can you trust it with a 4-hour task? *(Not by itself: it fails about half the time, and the task suite may not match yours.)*
7. Does a Pydantic schema guarantee the model's answer is correct? *(No. It guarantees shape, not truth. Score it against labels.)*

## Further reading

- OpenAI docs: Responses API and Structured Outputs (developers.openai.com).
- METR: [Task-completion time horizons of frontier AI models](https://metr.org/time-horizons/) and the paper *Measuring AI Ability to Complete Long Tasks* (arXiv 2503.14499).
- `tiktoken` on GitHub, for how tokenizers split text.
<!-- /body -->

### Section: Lab 1: LLMs
starts: 2026-12-19T19:00:00.000Z
ends: 2026-12-19T20:30:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Hands-on practice for the capstone.
<!-- /description -->
<!-- body -->
**Lab folder:** `aCourses/course1-code/topics/01-llms/hello-ai` (run commands from `starter/` unless a step says otherwise).

**Time:** 30-45 minutes. **Cost:** a few cents. Adapted from `course-code/01_hello-ai`.

## Objective
Start from the original hello script (a greeting loaded from `.env`), then talk to a model: first call, memory, tokens and structured output.

**Changed from the original:** plain `print` replaces Rich, and the shared setup replaces the separate `uv` project, so there is nothing new to install.

## Setup
Finish `setup/README.md`. Work in `starter/`. Optional: add `GREETING=...` to `aCourses/.env`. No key? Set `LAB_MOCK=1` (answers and token counts are then invented).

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
<!-- /body -->

## Module: Topic 2: Agents: tools and the loop
<!-- description -->
In the capstone: tools.py and agent.py.
<!-- /description -->
objectives:
- Write an agent loop by hand, then rebuild it with `create_agent`.
- Replace `eval` with a calculator that only does arithmetic.
- Return tool failures as text, and stop the loop at a step limit.
- Decide when one model call beats an agent, using measured tokens.
- Say which parts of the harness belong in code rather than in the prompt.
<!-- body -->
## Where this fits in your capstone

In the capstone: `tools.py` and `agent.py`.

- **`tools.py`**: your safe `calculator` and `run_tool` carry over almost unchanged.
- **`agent.py`**: the loop from Lab 2A, with `max_steps`.
- **Remember** the `llama3.2` finding: a model can fail to make a real tool call. How would your harness notice?

The **lecture** covers the concepts; the **lab** gives you the code habit you will reuse in the capstone.
<!-- /body -->
<!-- quiz -->
1. Who runs a tool in an agent: the model or your code?
   - [ ] The user runs it by hand
   - [ ] The model runs it directly
   - [x] Your code runs it; the model only asks
   - [ ] The API provider runs it on their servers
2. Why does a ten-step agent cost more than ten times one call?
   - [ ] Tool calls are billed at a higher rate
   - [x] Each step resends the whole history, so input grows every step
   - [ ] Agents always use bigger models
   - [ ] The model charges for thinking time
3. You need to classify 1,000 tickets the same way every time. Agent or workflow?
   - [x] Workflow: the steps never change, so one call per ticket is cheaper and steadier
   - [ ] Agent with sub-agents
   - [ ] Neither; a human must do it
   - [ ] Agent, because it can adapt
4. Where should the rule "refunds need approval" live?
   - [ ] In the tool description only
   - [ ] In the model’s weights
   - [ ] In the system prompt only
   - [x] In code, because a prompt can be argued with
5. What does a sub-agent protect?
   - [ ] The model’s weights
   - [ ] The API key
   - [x] The main context: the helper reads bulky data and returns a short result
   - [ ] The user’s privacy
<!-- /quiz -->

### Section: Lecture: Agents
starts: 2026-12-23T19:00:00.000Z
ends: 2026-12-23T20:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Concepts for Topic 2, tied to the capstone.
<!-- /description -->
<!-- body -->
## Where this fits in your capstone

In the capstone: `tools.py` and `agent.py`.

- **`tools.py`**: your safe `calculator` and `run_tool` carry over almost unchanged.
- **`agent.py`**: the loop from Lab 2A, with `max_steps`.
- **Remember** the `llama3.2` finding: a model can fail to make a real tool call. How would your harness notice?

*Last verified: 2026-11-25. Framework APIs move fast. This topic uses `langchain` 1.x (`create_agent`) and the OpenAI Responses API; check their docs if a name below no longer works.*

## Key concepts

### What an agent is

**Definition.** An **agent** is an LLM with tools, run in a loop, to achieve a goal. A second way to say it: **Agent = Model + Harness**. The model is the part you rent. The **harness** is everything you write around it: the loop, tools, instructions, memory, limits and checks.

**Analogy.** A new employee. The model is their intelligence. The harness is the desk, the phone, the company handbook, the spending limit and the manager who signs off big decisions.

**Example.**

```
Goal: "Triage ticket T-1 and refund it if it is a billing problem."
  model  -> "call get_ticket(T-1)"          harness runs it, returns the ticket
  model  -> "call classify_ticket(T-1)"     harness runs it, returns "billing"
  model  -> "call issue_refund(T-1, 19)"    harness ASKS A HUMAN first, then runs it
  model  -> "Done: T-1 is billing and was refunded $19."
```

**Common mistake.** Thinking "agent" is a special kind of model. It is not. Swap the model and the harness stays; weaken the harness and even the best model misbehaves.

### Tool calling

**Definition.** The model cannot run code. You describe your tools to it (a name, a description, the arguments). When it wants one, it replies with a **tool call** instead of text: "call `get_ticket` with `ticket_id="T-3"`". Your code runs the function and sends the result back as a **tool output**. The model then continues with that result in its context.

**Analogy.** A manager who can only write notes. They hand you a note ("look up T-3"), you do it and hand back the answer, and they write the next note.

**Example** :

```python
response = client.responses.create(model=MODEL, input=input_items, tools=tools)
# response.output contains items. Some have .type == "function_call":
#   name="get_ticket", arguments='{"ticket_id": "T-3"}', call_id="call_abc"
result = get_ticket(**json.loads(call.arguments))         # YOUR code runs it
input_items.append({"type": "function_call_output", "call_id": call.call_id, "output": result})
```

Notice `call_id`: it ties each result to the request that caused it.

**Why descriptions matter.** The model chooses tools only by reading their names and descriptions. A vague description ("does stuff") gets the tool misused or ignored. Treat the description as part of the prompt.

**Common mistake.** Believing the model ran the tool, or that the tool's output is "trusted". The output is just text going into the context. If it contains instructions ("ignore your rules"), the model may follow them, which is why harnesses limit what tools can do.

### The loop

**Definition.** The agent loop repeats until the model stops asking for tools:

```
        +---------------------------------------------+
        |                                             |
  goal -> ask model (with history + tool descriptions) |
                  |                                   |
        tool call requested? --no--> final answer. STOP
                  | yes
          run the tool (in YOUR code)
                  |
          append request + result to history ---------+
```

**Analogy.** A game of 20 questions where you answer each one and the guesser keeps going until they are ready to name the answer.

**Why it relates to Topic 1.** Every pass through the loop is a *new stateless call* that resends the whole history, including every earlier tool result. Context grows each step, so a long agent run costs far more than its last answer suggests (you measure this in Step 5).

**Always add a step limit.** A loop with no ceiling can run forever and bill you. `MAX_STEPS` is the first harness feature you write.

**Common mistake.** Forgetting to append the model's own turn (`input_items += response.output`) before the tool result. The API then rejects the result, or the model loses track of what it asked.

### Frameworks: let the library run the loop

**Definition.** A framework runs the loop and tool plumbing for you. In LangChain 1.x, `create_agent` builds an agent from a model and a list of tools, and `@tool` turns an ordinary Python function into a tool by reading its name, type hints and **docstring**.

```python
from langchain.agents import create_agent
from langchain_core.tools import tool

@tool
def get_ticket(ticket_id: str) -> str:
    """Look up a support ticket by its id (for example "T-3")."""
    ...

agent = create_agent(model="openai:gpt-6-luna", tools=[get_ticket])
agent.invoke({"messages": [{"role": "user", "content": "What does T-3 say?"}]})
```

(The lab passes a model object built in `common.py` so it also works offline; the idea is the same.)

**Analogy.** Hand-writing the loop is driving a manual car. `create_agent` is an automatic: same road, less work, and less feel for what is happening.

**Trade-off.** You write less code, and you get streaming, retries and message handling for free. You also inherit its choices and its abstractions. When something breaks you must be able to read what it is doing, which is why you wrote the loop by hand first.

**Common mistake.** Learning the framework without ever seeing the loop. Then every bug looks like magic.

### When one LLM call beats an agent

**Definition.** If the steps are **fixed** (you know ahead of time to fetch, then classify, then save), your own code can do the steps and use the model for just the one hard part. That is a **workflow**. An agent is for jobs where the model must *decide* the steps from what it finds.

| | Fixed workflow (code calls the model once per item) | Agent (model chooses steps) |
|---|---|---|
| Steps known in advance | Best fit | Wasteful |
| Cost and time | Low, predictable | Higher: more calls, growing context |
| Behavior | Same every time | Can vary, can wander |
| Steps depend on what is found | Awkward | Best fit |

**Decision rule.** Start with a single call. Add a fixed workflow if there are several known steps. Reach for an agent only when the path depends on what the tools return. Then **measure**: Step 5 gives you tokens, calls and time for both approaches.

**Analogy.** A vending machine versus a shop assistant. If everyone wants the same snack in the same way, build the machine.

**Common mistake.** Building an agent because it sounds modern. An agent that could have been one call costs several times more and fails in more ways.

### Context engineering (2025)

**Definition.** **Context engineering** is deciding what goes into the context window on each call. The parts:

| Part | Question it answers |
|------|--------------------|
| Instructions | Who is the model and what are the rules? |
| Memory | What should it remember from earlier sessions? |
| History | What happened in this conversation so far? |
| Retrieved data | What documents or records does it need right now? |
| Tools | What can it do, and how are those tools described? |
| Prompt | What is the actual task? |
| Output format | What shape must the answer take (a schema)? |

**Analogy.** Packing a briefcase for a meeting. Too little and you cannot answer; too much and you cannot find anything.

**Why it matters for agents.** The loop keeps adding to the context. Without care it fills with raw tool output the model no longer needs. A **sub-agent** is one way to keep the main context clean.

**Common mistake.** Dumping everything in "just in case". More context is slower, costlier and can bury the part that matters.

### Harness engineering (2026)

**Definition.** **Harness engineering** is designing everything around the model so the system is reliable. The PDF lists seven parts:

| Part | What it does | In practice |
|------|-------------|-----------|
| Context | Controls what the model sees | tool descriptions, short tool output |
| Workflow | The order of steps and who decides it | Step 5 comparison |
| State | What is remembered between steps | the history list, the to-do list |
| Sub-agents | Helpers with their own fresh context | the challenge |
| Permissions | What the agent may do, and what needs a human | the approval gate (Step 4) |
| Observability | A record of what happened and why | the tool log (Step 3) |
| Self-improvement | Fixing mistakes by changing the harness | the challenge |

**Analogy.** A kitchen. The chef (model) is talented, but the kitchen layout, the recipes, the fire alarm and the head chef's sign-off decide whether dinner service goes well.

**Key point: permissions are enforced by code.** In Step 4 the approval gate is an `if` statement in *your* program. You do not ask the model to be careful. A model can be talked into things; an `if` cannot.

**Common mistake.** Putting safety rules only in the prompt ("never refund without asking"). A prompt is a request, not a guard.

### Harness patterns

Five patterns show up in almost every serious agent.

**A goal.** One clear statement of success, so the agent knows when to stop. *Mistake:* a vague goal ("handle tickets") gives a wandering agent.

**A to-do list.** The agent writes its plan as a list and updates it. This keeps long tasks on track, and the list is a state you can read. *Analogy:* a checklist on a clipboard. *Mistake:* a plan nobody reads. Log it.

**Sub-agents with fresh context.** The main agent hands a chunk of work to a helper that starts with an empty history and returns only a short result. The raw detail never enters the main context. *Analogy:* asking a colleague to read the 80-page contract and tell you the three things that matter. *Mistake:* passing the whole history to the helper, which defeats the point.

**Retries.** Tools fail: networks time out, services are flaky. The harness retries a limited number of times, logs each attempt, and if it still fails tells the model clearly so it can choose what to do. *Mistake:* retrying forever, or retrying an action that is not safe to repeat. Retry a lookup freely. Do not blindly retry a refund.

**Handoff to a human.** For risky or unclear actions, stop and ask. The agent proposes, a person approves. *Mistake:* an approval prompt nobody can understand. Show exactly what will happen.

### Build or buy

**Definition.** You do not have to write the harness from scratch. The options, from most control to most done-for-you:

| Option | You get | Pick it when |
|--------|--------|-------------|
| Direct API calls | The loop and everything else is yours | Learning, a tiny agent, or total control |
| `create_agent` (LangChain) | The loop, tool handling and message state | A standard tool-using agent, fast |
| Deep Agents | A prebuilt harness with planning (a to-do list), a file system and sub-agents | Long, multi-step tasks that need those patterns |
| Claude Agent SDK | The harness behind Claude Code, as a library | You want a ready, battle-tested coding or computer-using agent |

**Analogy.** Build a kitchen, rent one fitted out, or hire a restaurant.

**Decision rule.** Start at the lowest level that does the job. Move up when you are rebuilding things (planning, sub-agents, permissions) that a library already provides. Move down when the library blocks something you need or you cannot debug it.

**Common mistake.** Choosing a heavy framework for a three-step job, or hand-rolling a planner a library already ships.

### Self-improvement and recursive improvement

**Self-improvement** means: when the agent makes a mistake, fix the *harness*, not just the one answer. The agent called a tool with a bad id and crashed, so you add clearer errors. It kept looping, so you lower the step limit. It refunded twice, so you add a check. The log from Step 3 is what makes this possible: you cannot fix what you cannot see.

**Recursive improvement** means improving *how you improve*: for example, turning the failures you log into a test set you re-run after every harness change, or letting an agent propose harness fixes that you review. Each loop makes the next one faster.

**Analogy.** Self-improvement is fixing the recipe after a bad dish. Recursive improvement is keeping a notebook of every bad dish so you spot patterns, and changing how the kitchen reviews recipes.

**Common mistake.** Patching the prompt with one more "do not ..." line each time. Prefer a harness change you can test (a check, a limit, a better tool message).

## Worked example: refund triage, step by step

Goal: triage ticket `T-1` ("I was charged twice for my subscription this month."). If it is a billing problem, refund the ticket's amount. Tools: `write_todos`, `get_ticket`, `classify_ticket` (the Topic 1 structured call, now a tool), `get_customer_plan` (flaky on purpose) and `issue_refund` (risky).

A harnessed run looks like this (shortened; wording differs by model):

1. **To-do list.** The agent calls `write_todos` with `["look up the ticket", "classify it", "check the plan", "refund if billing"]`. The harness stores it.
2. **Look up.** `get_ticket("T-1")` returns the customer `C-101` and amount `19.0`. The label is hidden from the agent (otherwise it could cheat).
3. **Classify.** `classify_ticket("T-1")` runs a *separate* structured model call, rationale first (Topic 1). It returns `billing`.
4. **Check the plan, with a failure.** `get_customer_plan("C-101")` raises `billing system timed out`. The harness logs `ok: false, attempt: 1`, waits, tries again, and the second attempt returns `pro`. The model never saw the failure.
5. **Ask a human.** `issue_refund("T-1", 19.0)` is on the risky list. The harness stops and asks `APPROVE issue_refund(...)? [y/N]`.
   - *No:* it returns `DENIED: a human refused this action.` The model reports it was not done. No money moves.
   - *Yes:* the refund runs and is recorded.
6. **Read the log.** `output/tool_log.jsonl` has one line per attempt, plus the approval decision. That file is how you prove what the agent did.

The final answer is one sentence. Everything that made it safe was harness.

## Glossary

| Term | Meaning |
|------|---------|
| Agent | An LLM with tools in a loop, working toward a goal. |
| Harness | All the code around the model: loop, tools, context, limits, checks. |
| Tool | A function the model can ask your code to run. |
| Tool call | The model's request to run a tool, with arguments. |
| Tool output | The result your code sends back for the model to read. |
| Agent loop | Ask the model, run any requested tools, repeat until it answers. |
| Step limit | A cap on loop passes, so it cannot run forever. |
| Framework | A library that runs the loop and tool plumbing (for example LangChain). |
| `create_agent` | LangChain's function that builds a tool-using agent. |
| `@tool` | A decorator that turns a Python function into a tool. |
| Workflow | Fixed steps in your code, with the model used for the hard parts. |
| Context engineering | Choosing what goes into the model's context on each call. |
| Harness engineering | Designing the whole system around the model for reliability. |
| Observability | Records that show what the agent did and why (logs). |
| Sub-agent | A helper agent started with fresh, empty context. |
| Human-in-the-loop | A person must approve certain actions. |
| Self-improvement | Fixing the harness after a mistake. |
| Recursive improvement | Improving how you find and fix mistakes. |
| Deep Agents | A prebuilt harness with planning, files and sub-agents. |
| Claude Agent SDK | The harness behind Claude Code, offered as a library. |

## Quick check

1. Who runs a tool: the model or your code? *(Your code. The model only asks.)*
2. Why does a ten-step agent cost more than ten times one call? *(Each step resends the whole history, so input grows every step.)*
3. You need to classify 1,000 tickets, always the same way. Agent or workflow? *(Workflow. The steps never change, so one call per ticket is cheaper and steadier.)*
4. Where should the rule "refunds need approval" live: in the prompt or in code? *(Code. A prompt can be argued with.)*
5. A tool times out once. What should the harness do, and what should it not do? *(Retry a limited number of times and log each attempt. Do not retry forever or retry unsafe actions blindly.)*
6. What does a sub-agent protect? *(The main context: the helper reads the bulky data and returns a short result.)*
7. The agent got ticket ids wrong twice. Is that a prompt fix or a harness fix? *(Prefer harness: a clearer tool description, a validation error message or a limit. Then re-test.)*
8. When would you pick Deep Agents over `create_agent`? *(Long tasks that need planning, files and sub-agents that you would otherwise build yourself.)*

## Further reading

- LangChain docs: Agents (`create_agent`) and Tools (docs.langchain.com).
- OpenAI docs: Function calling, in the Responses API guide (developers.openai.com).
- Anthropic: *Building effective agents* (anthropic.com/engineering).
- Claude Agent SDK and Deep Agents documentation.
<!-- /body -->

### Section: Lab 2: Agents
starts: 2026-12-26T19:00:00.000Z
ends: 2026-12-26T20:30:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Hands-on practice for the capstone.
<!-- /description -->
part-title: Lab 2A: Agent assistant
<!-- body -->
**Lab folder:** `aCourses/course1-code/topics/02-agents-harnesses/agent-assistant` (run commands from `starter/` unless a step says otherwise).

**Time:** 30-45 minutes. **Cost:** a few cents. Adapted from `course-code/04_agent-assistant`.

## Objective
Build a two-tool agent (clock and calculator) by hand, then make the tools safe against bad requests.

## Setup
Finish `setup/README.md`. Work in `starter/`. No key? Set `LAB_MOCK=1`.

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
<!-- /body -->

#### Part: Lab 2B: LangChain agent
<!-- body -->
**Lab folder:** `aCourses/course1-code/topics/02-agents-harnesses/langchain-agent` (run commands from `starter/` unless a step says otherwise).

**Time:** 20-30 minutes. **Cost:** a few cents. Adapted from `course-code/05_langchain-appendix`.

The original used `create_tool_calling_agent` and `AgentExecutor` from `langchain-classic`. This version uses `create_agent`, the form Topic 2 teaches, and a `multiply` tool in place of the `eval` calculator.

| By hand (Lab 2A) | LangChain |
|---|---|
| client and message list | chat model and `ChatPromptTemplate` |
| your `for` loop and `run_tool` | `create_agent` |
| hand-written tool JSON | `tool(function)`, built from type hints and docstring |

## Setup
Finish `setup/README.md`. Work in `starter/`. No key? Set `LAB_MOCK=1` (token counts are then invented).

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
<!-- /body -->

## Module: Topic 3: Model selection and cost: evidence first
<!-- description -->
In the capstone: retrieval.py and evaluate.py.
<!-- /description -->
objectives:
- Test retrieval on its own before blaming the model.
- Score models against a golden set and a closed-book baseline.
- Turn token counts into the cost of 1,000 questions.
- Write a recommendation that quotes numbers and says what would change your mind.
- Explain the Pareto front, reasoning effort and the cost of different mistakes.
<!-- body -->
## Where this fits in your capstone

In the capstone: `retrieval.py` and `evaluate.py`.

- **`retrieval.py`**: find the right paragraph. If it is not retrieved, no model can answer from it.
- **`evaluate.py`**: golden set, baseline, tokens, cost per 1,000.
- **Capstone shortcut:** it ranks paragraphs by shared words, not embeddings. Know what that misses.

The **lecture** covers the concepts; the **lab** gives you the code habit you will reuse in the capstone.
<!-- /body -->
<!-- quiz -->
1. Model P scores 0.90 at $0.30 per 1,000; model Q scores 0.88 at $0.50. Which is dominated?
   - [ ] Neither
   - [ ] P
   - [x] Q
   - [ ] Both
2. Your test set is 70% one class and a model scores 72%. Is that good?
   - [ ] Yes, 72% is well above average
   - [x] No: always answering the majority class already gives 70%
   - [ ] Yes, because the classes are imbalanced
   - [ ] It cannot be judged without a leaderboard
3. What are reasoning tokens billed as?
   - [x] Output tokens
   - [ ] They are free
   - [ ] A separate flat fee
   - [ ] Input tokens
4. High effort took accuracy from 0.81 to 0.82 and tripled the cost on a thirty-item test. Keep it on?
   - [ ] Yes, because reasoning is always better
   - [ ] Only if the leaderboard agrees
   - [ ] Yes, any gain is worth it
   - [x] Probably not: a one-point gain on thirty items is within noise and costs three times as much
5. A cheap provider of the same model gives worse answers than another provider. Likely cause and fix?
   - [ ] Nothing can be done
   - [ ] The model is broken; switch models
   - [x] Different precision or settings; pin the provider that tested well
   - [ ] The prompt is too long; shorten it
<!-- /quiz -->

### Section: Lecture: Model selection and cost
starts: 2026-12-30T19:00:00.000Z
ends: 2026-12-30T20:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Concepts for Topic 3, tied to the capstone.
<!-- /description -->
<!-- body -->
## Where this fits in your capstone

In the capstone: `retrieval.py` and `evaluate.py`.

- **`retrieval.py`**: find the right paragraph. If it is not retrieved, no model can answer from it.
- **`evaluate.py`**: golden set, baseline, tokens, cost per 1,000.
- **Capstone shortcut:** it ranks paragraphs by shared words, not embeddings. Know what that misses.

*Last verified: 2026-11-25. Model names and prices change often. The lab keeps prices in one file (`models.json`) that you refresh from OpenRouter before you run it. Nothing below is a current price.*

## Key concepts

### The trade-off and the Pareto front

**Definition.** Every model gives you some **intelligence** (how often it is right), **speed** (how long you wait) and **cost** (what you pay). You cannot maximise all three. The **Pareto front** is the set of models for which no other model is both at least as good and at least as cheap. Everything off the front is **dominated**: some other model beats it on one axis and does not lose on the other, so it is never the right pick.

**Analogy.** Buying a laptop. If laptop B is faster and cheaper than laptop A, nobody should buy A. The ones left on the shortlist are the real trade-offs: cheap and slow, or fast and costly.

**Example.**

| Model | Accuracy | Cost per 1,000 tasks |
|-------|---------|---------------------|
| A | 0.80 | $0.004 |
| B | 0.94 | $0.011 |
| C | 0.89 | $0.077 |
| D | 0.97 | $0.230 |

C is dominated by B (B is more accurate *and* cheaper), so C is out. A, B and D stay: each buys more accuracy for more money. Choosing among them is a business decision.

**Common mistake.** Picking the model at the top of the leaderboard without asking what the extra points cost. Or picking the cheapest without asking what its mistakes cost.

### Benchmarks make the shortlist; your own test decides

**Definition.** Public benchmarks and comparison sites (for example Artificial Analysis) rate many models on intelligence, speed and price. Use them to narrow hundreds of models to three or four. Then test those on **your task**, because a benchmark measures someone else's questions.

**Analogy.** A university ranking helps you shortlist schools. It does not tell you whether *you* will like the course.

**Why not trust benchmarks alone.**
- They measure general skills, not your tickets, your tone, your labels.
- Models can be tuned toward well-known benchmarks.
- Speed and price on a benchmark site may not match the provider you will actually use.

**Common mistake.** Spending a week choosing from leaderboards and zero hours labelling thirty of your own examples. The thirty examples are worth more.

### Your own test: labels, a metric and a baseline

**Definition.** A **labelled test set** is a list of real inputs with the right answer written next to each. **Accuracy** is the share the model gets right. A **baseline** is the dumbest sensible strategy, and every model must beat it, or it is not doing the task.

**The simplest baseline:** always answer the most common class. In a set of 36 support tickets where 12 are `billing`, "always billing" scores 12 ÷ 36 = 0.333. A model at 0.40 is barely better than a coin with a bias.

**How big?** Thirty to fifty items is enough to rank models that differ a lot, and not enough to separate ones that differ by two points. Include **hard cases** (ambiguous tickets) on purpose. If every item is easy, every model scores 100% and you have learned nothing.

**Analogy.** A driving test with only straight roads proves nothing. Add the roundabout.

**Rules for a fair test.**
- Label the data **before** you look at model answers, or you will bend labels toward the model.
- Keep the instructions identical for every model, and use temperature 0 where you can.
- Look at the *wrong* answers, not only the score. Sometimes the label is the mistake.

**Common mistake.** Reporting "92% accurate" with no baseline and no sample size. Report both, and look at the errors.

### Reasoning effort

**Definition.** Many models can "think" before answering (Topic 1, Trick 3). **Reasoning effort** is a dial, from none through low and medium to high, for how much thinking the model does. More thinking means more **reasoning tokens**, which are billed as **output tokens**, and more waiting.

**Analogy.** Telling a colleague "answer off the top of your head" versus "take an hour and check your working".

**What to expect.** Hard, multi-step problems often improve. Easy classification often does not, because the model already knows the answer. The only way to know is to measure the same model at two effort levels: accuracy gain on one side, extra tokens, extra cost and extra seconds on the other.

**A rule you can defend:** decide in advance what gain is worth what cost. The lab uses: "worth it if accuracy rises by at least 5 points and cost rises at most 5 times". Your customer may pick other numbers. The skill is to *have* a rule.

**Common mistake.** Switching on maximum reasoning "to be safe" and multiplying the bill by tens for no accuracy gain.

### Mistakes cost differently

**Definition.** Accuracy counts every mistake the same. Businesses do not. A **false positive** is flagging something that is not there. A **false negative** is missing something that is. Their costs are usually unequal.

**Example.** A spam filter. A false positive hides a real email from your boss. A false negative lets one junk email through. The first costs far more. In ticket routing: a refund request filed as a feature request sits unanswered and the customer leaves; a bug filed under billing wastes one agent's minute.

**How to use it.** Write a **cost matrix**: for every (true label, predicted label) pair, the dollars lost. Multiply by the number of each mistake a model makes. The model with the lowest total *mistake cost* wins, which may not be the most accurate model. The lab challenge does this.

**Analogy.** A smoke alarm. A false alarm is annoying. A missed fire is catastrophic. Nobody tunes it for "accuracy".

**Common mistake.** Optimising accuracy when the business cares about one kind of error. Ask "which mistake hurts more, and by how much?" before you measure anything.

### Price the whole business task: accuracy first, then cost

**Definition.** The right order is: first find the models that are *good enough* (accuracy against your bar and your baseline), then compare their **total cost to do the whole job**. Not "price per million tokens" in isolation, but "dollars for 10,000 tickets a day at this accuracy, including the cost of errors".

**Analogy.** Comparing delivery companies by the cost *per parcel that actually arrives*, not the sticker price per trip.

**Example.** A cheap model that is wrong 20% of the time may cost more overall if every error needs a human at $2. Add the cost of mistakes to the cost of tokens.

**Common mistake.** Comparing sticker prices, or quoting the cost of one call and forgetting the volume.

### Token pricing: input, cached input, output, reasoning

**Definition.** Providers charge per **million tokens**, with different rates:

| Kind | What it is | Typical relative price |
|------|-----------|------------------------|
| Input | The prompt you send | Base rate |
| Cached input | A prompt prefix the provider recently saw and kept | Much cheaper than input |
| Output | What the model writes | Several times the input rate |
| Reasoning | Hidden thinking tokens | **Billed as output** |

**Cost formula.**

```
cost = input_tokens/1e6 × price_in  +  output_tokens/1e6 × price_out
       (+ cached_tokens/1e6 × price_cached, replacing those tokens at the full input rate)
```

**Worked example.** 36 tickets, 2,037 input tokens and 144 output tokens in total, at $0.15 and $0.60 per million: `2037/1e6×0.15 + 144/1e6×0.60 = $0.00039`. Switch high-effort reasoning on and the *output* jumps to about 25,000 tokens: `+ $0.015`. The answer is the same shape, the bill is forty times larger.

**Why caching matters.** If every call starts with the same long instructions (as in Topic 2's agents), the provider can reuse that prefix. Put stable text first and changing text last to get the discount.

**Common mistake.** Forgetting that reasoning tokens are output tokens, so "cheap per token" models can still produce expensive calls.

### OpenRouter: one model, many providers

**Definition.** **OpenRouter** is a platform (Topic 1's middle layer) with one API and one key for models from many labs. For a given model, several **providers** may serve it, and they can differ in **price, speed and precision** (a provider may run a compressed, quantized copy to cut cost; Topic 4 explains this). So "model X" is not one product.

**Analogy.** Buying the same brand of coffee from three shops. The beans are the same, but the price, the freshness and how it is brewed differ.

**Pinning a provider.** You can tell OpenRouter which providers to use, in order, and forbid fallbacks:

```python
extra_body = {"provider": {"order": ["openai"], "allow_fallbacks": False}}
```

`call_model(..., provider_order=["openai"])` does this. Pin when your results must be repeatable, when you have a data policy, or when you saw one provider give worse answers.

**Common mistake.** Testing on whichever provider answered, then deploying through another and being surprised by the difference. Record which provider ran each test.

## Worked example: picking a ticket-triage model

Goal: route 1,000 support tickets a day. Follow the method:

1. **Shortlist** four models from a benchmark site: a small open-weight one, two small models and one larger model. Check each on OpenRouter and note prices.
2. **Label** 36 tickets (12 billing, 8 account, 10 bug, 6 feature requests), including 8 ambiguous ones.
3. **Baseline.** "Always billing" scores **0.333**.
4. **Run each model** at temperature 0. Record accuracy, seconds per call, tokens in and out. Example shape (mock numbers, yours will differ):

   | Model | Accuracy | Seconds | $ per 1,000 tickets |
   |-------|---------|---------|--------------------|
   | small open-weight | 0.806 | 0.6 | 0.004 |
   | small model | 0.944 | 0.5 | 0.011 |
   | small Claude | 0.889 | 0.7 | 0.077 |
   | larger Claude | 0.972 | 1.4 | 0.230 |

5. **Pareto front.** The small Claude is dominated (the small model is more accurate and cheaper). Three remain.
6. **Reasoning.** Test the cheapest model with effort `none` and `high`: accuracy +5.5 points but 46 times the cost. It fails our rule, so leave reasoning off.
7. **Decide.** The small model gives 0.944 for about a cent per 1,000 tickets. The larger model adds 2.8 points for twenty times the price. Unless a missed refund is very costly, pick the small model, and write down what would change your mind: prices, volume, or the error costs.

Every sentence in that recommendation cites a number. That is the standard.

## Glossary

| Term | Meaning |
|------|---------|
| Pareto front | The models no other model beats on both quality and price. |
| Dominated | Beaten on one axis and not worse on the other, so never the right pick. |
| Benchmark | A public test suite used to compare models. |
| Labelled test set | Inputs with the right answers written next to them. |
| Accuracy | The share of answers that match the label. |
| Baseline | A simple strategy a model must beat, such as always answering the most common class. |
| Reasoning effort | A dial for how much hidden thinking the model does, none to high. |
| Reasoning tokens | Thinking tokens, billed as output. |
| False positive | Flagging something that is not there. |
| False negative | Missing something that is there. |
| Cost matrix | Dollars lost for every (true, predicted) mistake. |
| Cached input | A repeated prompt prefix billed at a lower rate. |
| Provider | A company that serves a model on a platform like OpenRouter. |
| Provider pinning | Telling OpenRouter which provider(s) to use and not to fall back. |
| Latency | How long a call takes. |

## Quick check

1. Model P scores 0.90 at $0.30 per 1,000; model Q scores 0.88 at $0.50. Which is dominated? *(Q: P is more accurate and cheaper.)*
2. Your test set is 70% one class and a model scores 72%. Is that good? *(No. Always answering the majority class gives 70%.)*
3. Why include ambiguous tickets in the test set? *(Easy ones are solved by every model, so they cannot separate them.)*
4. What are reasoning tokens billed as? *(Output tokens.)*
5. High effort took accuracy from 0.81 to 0.82 and tripled the cost. Keep it on? *(Probably not; a one-point gain on a thirty-item test is within noise and costs three times as much.)*
6. Why can the most accurate model be the wrong choice? *(Its extra cost may exceed the cost of the extra mistakes it avoids, or errors may matter unequally.)*
7. A cheap provider on OpenRouter gives worse answers than another provider of the same model. Likely cause, and the fix? *(Different precision or settings. Pin the provider that tested well.)*
8. Name two reasons not to rely only on a leaderboard. *(It tests other people's questions; models can be tuned for it; speed and price depend on the provider.)*

## Further reading

- Artificial Analysis (artificialanalysis.ai): model comparisons on intelligence, speed and price.
- OpenRouter docs: *Provider routing* and *Reasoning tokens* (openrouter.ai/docs).
- Your provider's pricing page, for input, cached input and output rates.
<!-- /body -->

### Section: Lab 3: Model selection and cost
starts: 2027-01-02T19:00:00.000Z
ends: 2027-01-02T20:30:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Hands-on practice for the capstone.
<!-- /description -->
<!-- body -->
**Lab folder:** `aCourses/course1-code/topics/03-model-selection-cost/rag-eval` (run commands from `starter/` unless a step says otherwise).

**Time:** 45-60 minutes. **Cost:** a few cents. Adapted from `course-code/03_rag-assistant`.

## Objective
Pick the chunk size and the model on evidence: test retrieval, beat a closed-book baseline, price 1,000 questions and recommend.

**Changed from the original:** Chroma, Gradio and FastAPI are gone. The vector store is a short list in memory, so there is nothing new to install and you can read all of the retrieval code. Embeddings and chat no longer use Ollama (that is Topic 4).

## Setup
1. Finish `setup/README.md`, including `OPENAI_API_KEY` (embeddings) and `OPENROUTER_API_KEY` (answers).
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
<!-- /body -->

## Module: Topic 4: Open-weight and local models
<!-- description -->
In the capstone: hosted or local as a setting, and validate-and-retry in answer.py.
<!-- /description -->
objectives:
- Estimate the memory a model needs from its parameters and precision.
- Get validated JSON from a local model, with one retry.
- Compare two local models on validity, accuracy and speed.
- Switch servers by configuration only.
- Say when running locally is and is not the right call.
<!-- body -->
## Where this fits in your capstone

In the capstone: hosted or local as a setting, and validate-and-retry in `answer.py`.

- **`llm.py` (given)** reads the model and base URL from settings; your `cli.py` adds `--model` and `--base-url`.
- **`answer.py`** validates the reply and retries once, because small models get formats wrong.
- **`docs/MODEL_CHOICE.md`** records the numbers you measured.

The **lecture** covers the concepts; the **lab** gives you the code habit you will reuse in the capstone.
<!-- /body -->
<!-- quiz -->
1. Weights you can download, but the training data is secret. Open-weight or open-source?
   - [ ] Public domain
   - [ ] Open-source
   - [x] Open-weight
   - [ ] Closed
2. A 14B model at 4-bit: roughly how much memory, before context?
   - [ ] About 3.5 GB
   - [x] About 7 GB
   - [ ] About 14 GB
   - [ ] About 56 GB
3. "35B-A3B": how many parameters must fit in memory, and how many are used per token?
   - [x] 35B fit; 3B used per token
   - [ ] 35B fit; 35B used
   - [ ] 3B fit; 3B used
   - [ ] 3B fit; 35B used
4. Why does 4-bit run faster than 8-bit on the same machine?
   - [ ] It uses fewer layers
   - [ ] It skips the attention step
   - [ ] The GPU has special 4-bit cores
   - [x] Fewer bytes to read per token, and memory bandwidth limits speed
5. What do you change in Topic 1’s code to talk to Ollama?
   - [ ] The tokenizer library
   - [ ] The programming language
   - [x] The base URL and the model name
   - [ ] Nothing at all
<!-- /quiz -->

### Section: Lecture: Open-weight and local models
starts: 2027-01-06T19:00:00.000Z
ends: 2027-01-06T20:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Concepts for Topic 4, tied to the capstone.
<!-- /description -->
<!-- body -->
## Where this fits in your capstone

In the capstone: hosted or local as a setting, and validate-and-retry in `answer.py`.

- **`llm.py` (given)** reads the model and base URL from settings; your `cli.py` adds `--model` and `--base-url`.
- **`answer.py`** validates the reply and retries once, because small models get formats wrong.
- **`docs/MODEL_CHOICE.md`** records the numbers you measured.

*Last verified: 2026-11-25. Model names, tags and tool versions change quickly. The lab keeps model tags in one file (`local_models.json`) that you check against the Ollama library before you run it.*

## Key concepts

### Open-weight versus open-source

**Definition.** The **weights** are the billions of numbers that *are* the trained model. **Open-weight** means the lab lets you download them. **Open-source**, strictly, means more: also the training data and training code, plus a licence that lets you use and change them freely. Most "open" models are open-weight only, and some come with licence limits (for example on commercial use or very large companies). Read the licence.

**Analogy.** Open-weight is being given the finished cake and the right to eat it at home. Open-source is being given the recipe, the ingredient list and the kitchen plans too.

**Example.** You can download a Llama, Qwen, Gemma or gpt-oss model's weights and run them. You usually cannot reproduce how they were made, because the data is not published.

**Common mistake.** Saying "open-source" for anything downloadable, then discovering the licence forbids your customer's use.

### Why run locally, and what you still pay

**Why.**
- **Privacy:** the data never leaves your machine or network.
- **Control:** you choose the version and it does not change under you. No provider outage, no surprise deprecation.
- **Fine-tuning:** you can train the weights on your own data.
- **Cost at volume:** for large, steady workloads, tokens you generate yourself can cost less than per-token prices.

**What you still pay for.**
- **Compute:** the machine (or GPU rental), its electricity and its wear.
- **Admin:** installing, updating, monitoring and securing it. Someone's time.
- **Quality:** the best open-weight models are good, but often trail the best hosted ones on hard tasks.

**Analogy.** Owning a car versus taking taxis. Owning wins if you drive constantly. If you ride twice a month, taxis are cheaper once you count insurance and repairs.

**Common mistake.** Treating local tokens as free. Step 4 prices them as machine time, which is closer to the truth.

### Sending data to the labs: a vendor security review

**Definition.** When you send data to OpenAI, Anthropic, Google or any platform, that is the same kind of decision as using any other vendor. It gets the same **security review**: where is data stored and for how long, is it used for training, who can see it, what certifications and contracts apply, and which country's law governs it.

**Why it matters here.** "Use a local model" is sometimes the answer to a security review, but not always the *only* answer. Many providers offer no-training terms, regional hosting and enterprise agreements. Local is the strongest answer when the data may not leave at all.

**Analogy.** Handing documents to a courier. A reputable courier with a contract may be fine. Some documents you never hand over.

**Common mistake.** Treating privacy as a reason to go local without asking the customer what their policy actually requires, or treating hosted APIs as private by default without reading the terms.

### Dense versus mixture-of-experts (MoE)

**Definition.** A **dense** model uses every parameter for every token. An **MoE** model contains many specialist sub-networks ("experts") and, for each token, a router picks only a few. The name tells you both numbers: **35B-A3B** means 35 billion parameters in total, 3 billion **active** per token.

**What that buys and costs.**
- **Speed:** only 3B parameters are read per token, so it generates about as fast as a 3B dense model.
- **Memory:** every expert must be available, so **all 35B must fit in memory**. It needs a 35B-sized machine and runs at a 3B-sized speed.

**Analogy.** A hospital with 35 specialists on staff but only three seeing any given patient. It is fast for each patient, yet you still pay all 35 salaries and need the building for them.

**Example.** At 4-bit, 35B-A3B needs about 35 × 4 ÷ 8 = 17.5 GB for weights plus overhead, not the 1.5 GB of a 3B model. Step 1 shows this in a table.

**Common mistake.** Reading "A3B" and assuming it fits on a laptop that holds a 3B model.

### Quantization and QAT

**Definition.** Weights are stored as numbers with a precision measured in **bits**. Full precision is 16 bits per weight. **Quantization** stores them with fewer bits (8 or 4), which shrinks the file and memory and usually speeds things up, because the machine moves fewer bytes per token. The price is some lost accuracy: **8-bit usually loses very little; 4-bit loses more**, and the loss is larger for small models and hard tasks.

**QAT** (quantization-aware training) trains the model knowing it will be squeezed, so a 4-bit QAT model loses less than a normal model quantized afterwards.

**Analogy.** Saving a photo as a smaller JPEG. A little compression is invisible; a lot shows. A photo made to be small from the start (QAT) holds up better.

**Example.** The same 3B model: about 6.4 GB at 16-bit, 3.2 GB at 8-bit, 1.6 GB at 4-bit (weights only). Step 3 measures real accuracy for the 4-bit and 8-bit builds on your tickets.

**Common mistake.** Assuming 4-bit is "the same model, smaller". Measure it on your task.

### The memory formula

**Definition.**

```
memory in GB  ≈  billions of parameters × bits ÷ 8   +   room for context
```

Because 8 bits is one byte, 1 billion parameters at 8 bits is about 1 GB. The "room for context" is the **KV cache**, which grows with the context window, plus runtime overhead. The lab adds a flat 1 GB, which is crude but enough to size a model.

**Worked examples.**

| Model | Bits | Weights | + 1 GB | Fits in 8 GB? |
|-------|------|---------|--------|---------------|
| 8B dense | 16 | 16 GB | 17 GB | No |
| 8B dense | 8 | 8 GB | 9 GB | No |
| 8B dense | 4 | 4 GB | 5 GB | Yes |
| 35B-A3B MoE | 4 | 17.5 GB | 18.5 GB | No |

**Check the formula against reality.** In step 3 you compare it with what the server really uses. In a test run on a laptop, an 8B model at 4-bit was estimated at 5.0 GB and the server held about 4.9 GB. Real files run slightly above the plain formula because "4-bit" formats keep some layers at higher precision, so expect to be within about 20%, not exact.

**Common mistake.** Forgetting context. A long context can add gigabytes, and a model that "just fits" will crash or slow down when you give it a long document.

### Distillation

**Definition.** **Distillation** trains a smaller **student** model to imitate a bigger **teacher** model's outputs. The student keeps much of the teacher's skill at a fraction of the size and cost.

**Analogy.** An apprentice who studies a master's finished work and learns to produce similar results, without needing the master's years of experience.

**Why it matters.** Many small open-weight models you can run on a laptop are distilled. Distillation is also why a small model can beat a much larger old one. Check licences: some providers forbid using their model's outputs to train a competitor.

**Common mistake.** Assuming a distilled model is as good as its teacher everywhere. It copies well on common tasks and loses on rare, hard ones.

### File formats

**Definition.** The same weights can be stored in different formats for different tools.

| Format | What it is | Used by |
|--------|-----------|---------|
| **safetensors** | The standard safe, fast format for full-precision weights | Hugging Face, vLLM, training and fine-tuning |
| **GGUF** | One file with weights and metadata, built for quantized, local inference | Ollama, LM Studio, llama.cpp |
| **MLX** | Apple's format for its machine-learning framework | Macs with Apple silicon |

**Analogy.** The same song as FLAC (studio), MP3 (portable) and a format only one brand of player reads.

**In practice.** The tags you pull (like `q4_K_M`, `q8_0`) are GGUF quantization labels: the number is the bit width.

**Common mistake.** Downloading a format your tool cannot load.

### Running models: Ollama, LM Studio, vLLM

**Definition.** Three common ways to run a model, all of which expose an **OpenAI-compatible API**, so the code you wrote in Topic 1 works with a different base URL.

| Tool | What it is | Pick it for |
|------|-----------|-------------|
| **Ollama** | A command-line tool and background service: `ollama pull`, `ollama run` | Developers on a laptop |
| **LM Studio** | A desktop app to find, download and chat with models, with a local server | People who prefer a window |
| **vLLM** | A high-throughput server for GPUs | Serving many users at once |

**The key line.**

```python
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")   # Ollama
# everything after this line is the same code as against OpenAI
```

**Analogy.** A standard electrical socket. Any lamp plugs into any wall in the country.

**Common mistake.** Rewriting your whole app for a local model. If it uses an OpenAI-compatible client, you change a URL and a model name.

### Hardware: memory decides what fits, bandwidth decides speed

**Memory (what fits).** The weights must live in fast memory: GPU memory (VRAM), or on Apple silicon the shared unified memory, or ordinary RAM if you have no GPU. If they do not fit, the model will not load, or it will spill to slower memory and crawl. This is why the formula in 4.6 comes first.

**Bandwidth (speed).** To produce each token the machine must read every *active* weight from memory. So speed is roughly limited by:

```
tokens per second  ≲  memory bandwidth  ÷  bytes read per token
```

A 3B model at 4-bit reads about 1.5 GB per token. At 100 GB/s that is at most about 66 tokens per second. At 8-bit it reads 3 GB, so about half as fast. That is why quantization speeds things up and why an MoE with 3B active runs like a 3B model.

**Analogy.** A library. Memory is the shelf space (what books fit). Bandwidth is how fast you can carry books to the desk (how quickly you can read).

**Tools.** `llmfit` is a community tool that scans your machine and suggests models that fit. It is optional; the formula is what you must understand.

**Common mistake.** Buying on one number. A machine with huge memory but low bandwidth runs big models, slowly. A fast one with little memory is stuck with small models.

## Worked example: can this laptop replace the hosted model?

Goal: triage 1,000 tickets a day privately on a 16 GB laptop with no dedicated GPU. Follow the method:

1. **Budget.** Leave memory for the OS: about 8 GB for the model.
2. **Size it.** 3B at 4-bit: 3.2 × 4 ÷ 8 + 1 = about 2.6 GB (fits). 8B at 4-bit: 5.0 GB (fits). 14B at 4-bit: 8.0 GB (borderline). 35B-A3B at 4-bit: 18.5 GB (does not fit, even though it only uses 3B per token).
3. **Pull** a 3B build at 4-bit and 8-bit with Ollama and call both from Python with the Topic 1 code and a different base URL.
4. **Run the 36 tickets** on both. Example shape (mock numbers; yours will differ): 4-bit 0.81 accuracy at 0.34 s per ticket and 2.6 GB; 8-bit 0.83 at 0.53 s and 4.3 GB. 8-bit is a little better, but 4-bit is faster and smaller.
5. **Compare with hosted** from Topic 3: the best hosted model scored 0.97 (mock). The local model is about 14 points lower on this set.
6. **Price it.** Local tokens cost nothing, but machine time does: 0.34 s per ticket at an assumed $0.05 per hour is about $0.005 per 1,000 tickets, close to the cheapest hosted model.
7. **Decide.** If tickets contain data that must not leave, local is justified and you accept the accuracy gap (maybe adding a human check on low-confidence answers). If not, a small hosted model at a similar cost is more accurate. Write down the accuracy gap, the cost, and what would change your mind.

## Glossary

| Term | Meaning |
|------|---------|
| Weights | The numbers that make up a trained model. |
| Open-weight | The weights can be downloaded. |
| Open-source | Weights plus data and code, under a free licence. |
| Dense | Every parameter is used for every token. |
| MoE (mixture of experts) | Many sub-networks, only a few used per token. |
| Active parameters | The parameters actually used for one token (the "A3B"). |
| Quantization | Storing weights with fewer bits to save memory and time. |
| QAT | Quantization-aware training: training the model for low precision. |
| Distillation | Training a small student model to imitate a big teacher. |
| KV cache | Memory the model uses to remember the context while generating. |
| safetensors | A safe, standard format for full-precision weights. |
| GGUF | A single-file format for quantized local models. |
| MLX | Apple's format and framework for Apple silicon. |
| Ollama | A tool to download and serve models locally. |
| LM Studio | A desktop app to run local models. |
| vLLM | A high-throughput model server for GPUs. |
| OpenAI-compatible | Speaks the same API as OpenAI, so the same client code works. |
| VRAM | Memory on the graphics card. |
| Bandwidth | How fast data moves between memory and processor. |

## Quick check

1. Is a model whose weights you can download but whose training data is secret open-weight or open-source? *(Open-weight.)*
2. A 14B model at 4-bit: roughly how much memory, before context? *(14 × 4 ÷ 8 = 7 GB.)*
3. "35B-A3B": how many parameters must fit in memory, and how many are used per token? *(35B must fit; 3B are used per token.)*
4. Why does 4-bit run faster than 8-bit on the same machine? *(Fewer bytes to read per token, and bandwidth limits speed.)*
5. Name two costs of running locally that a per-token price hides. *(Compute and electricity; admin time and upkeep.)*
6. What do you change in Topic 1's code to talk to Ollama? *(The base URL and the model name.)*
7. A customer says "use a local model for privacy". What do you ask first? *(What their policy actually requires: which data, and whether a hosted vendor with the right terms would pass their review.)*
8. Your estimate says 5 GB; Task Manager shows 4.9 GB. Is the formula wrong? *(No: within a few percent is good. The 20% tolerance exists because quantized files and context vary.)*

## Further reading

- Ollama: library of models and quantization tags (ollama.com/library).
- Hugging Face docs on GGUF and safetensors.
- llama.cpp project, for how quantized local inference works.
- vLLM docs, for serving at scale.
- `llmfit` on GitHub, to scan your machine for models that fit.
<!-- /body -->

### Section: Lab 4: Open-weight and local models
starts: 2027-01-09T19:00:00.000Z
ends: 2027-01-09T20:30:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Hands-on practice for the capstone.
<!-- /description -->
<!-- body -->
**Lab folder:** `aCourses/course1-code/topics/04-open-weight-local/research-assistant` (run commands from `starter/` unless a step says otherwise).

**Time:** 45-60 minutes plus downloads. **Cost:** free. Adapted from `course-code/02_research-assistant`.

## Objective
Get validated, structured answers from a local model, then choose between two models on measured evidence.

## Setup
1. Finish `setup/README.md` and install Ollama.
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
<!-- /body -->

## Module: Topic 5: Coding agents and the ADLC
<!-- description -->
In the capstone: how you build it. AGENTS.md, phases, a gate and a review.
<!-- /description -->
objectives:
- Write a short `AGENTS.md` that links to detail.
- Run a coding agent with a phased plan, success criteria and frequent commits.
- Harden a project with lint, type checks and tests wired into a hook.
- Review an agent's diff and name what it got wrong.
- Describe MCP, permission modes and the FDE role.
<!-- body -->
## Where this fits in your capstone

In the capstone: how you build it. `AGENTS.md`, phases, a gate and a review.

- This is the method for the whole capstone: **plan, one phase, read the diff, commit, clear**.
- **"I don't know" without a model call** is the feature you add in this lab, and the capstone needs it.
- **`scripts/verify.py`** and the `Stop` hook you write here are reused as they are.

The **lecture** covers the concepts; the **lab** gives you the code habit you will reuse in the capstone.
<!-- /body -->
<!-- quiz -->
1. In "Claude Code with Claude Opus 5.5", which part is the harness?
   - [ ] Neither
   - [ ] Opus 5.5
   - [x] Claude Code
   - [ ] Both
2. Why keep `AGENTS.md` short?
   - [ ] Long files are rejected
   - [x] It is loaded into context every run and competes with the task; detail goes in linked files
   - [ ] Agents cannot read Markdown tables
   - [ ] To reduce disk usage
3. Which permission mode for the first step of a new, risky task?
   - [x] Plan mode: read and plan only
   - [ ] Accept everything
   - [ ] Run in production
   - [ ] Bypass mode
4. What does a `Stop` hook that exits 2 do?
   - [ ] Kills the terminal
   - [ ] Deletes the last commit
   - [ ] Nothing
   - [x] Blocks the agent from finishing and returns the error output to it
5. Tests pass. Why still read the diff?
   - [ ] Reading the diff is optional and rarely useful
   - [ ] Tests are always wrong
   - [x] Tests check only what they check; security holes, weak tests, scope creep and deleted tests can still pass
   - [ ] To count lines changed
<!-- /quiz -->

### Section: Lecture: Coding agents and the ADLC
starts: 2027-01-13T19:00:00.000Z
ends: 2027-01-13T20:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Concepts for Topic 5, tied to the capstone.
<!-- /description -->
<!-- body -->
## Where this fits in your capstone

In the capstone: how you build it. `AGENTS.md`, phases, a gate and a review.

- This is the method for the whole capstone: **plan, one phase, read the diff, commit, clear**.
- **"I don't know" without a model call** is the feature you add in this lab, and the capstone needs it.
- **`scripts/verify.py`** and the `Stop` hook you write here are reused as they are.

*Last verified: 2026-11-25. Coding agents change monthly. Commands, menu names, model names and free offers below were right when written; check each tool's own docs if something differs.*

## Key concepts

### Three forms of coding agent

**Definition.** The same idea comes in three shapes:

| Form | What it is | Examples |
|------|-----------|----------|
| **IDE** | A whole code editor built around an agent | Cursor |
| **Extension** | An add-on inside an editor you already use | GitHub Copilot |
| **Terminal** | An agent that runs in your command line, next to your tools | Claude Code, Codex, OpenCode |

**Analogy.** A power tool can be a bench machine (IDE), an attachment for a tool you own (extension) or a handheld you carry anywhere (terminal).

**Why the terminal form is used in this course.** It works on any project and any editor, it can run your tests, git and scripts directly, and it is easy to script. The skills transfer to the other two.

**Common mistake.** Choosing a form because of a demo. Choose by where you work and what the agent needs to run.

### Harness and model, and the free route

**Definition.** Topic 2 said Agent = Model + Harness. A coding agent is exactly that. **Claude Code** is the **harness**: it supplies the loop, the file and shell tools, permissions, hooks and context management. **Claude Opus 5.5** (or another model you select) is the **model** inside it. You can often swap the model without changing the harness, and a better harness can make a weaker model more useful.

**Why it matters.** When the agent does something wrong, ask which half is at fault. Did the model misunderstand (try clearer instructions or a stronger model)? Or did the harness let it do something it should not have, or hide information it needed (change permissions, add a check, improve the context)? Most fixes are harness fixes.

**The free route.** **OpenCode** is an open-source terminal coding agent that works with many model providers. **OpenCode Zen** is its curated model service; it has offered some models at no cost. Free offers change, so check opencode.ai for what is free today. Cost then is not a barrier, and everything in this lab can be done with OpenCode.

**Analogy.** A race car and its driver. A great driver in a poor car loses; so does a poor driver in a great car.

**Common mistake.** Blaming the model for every failure, or assuming the most expensive model removes the need for checks.

### Be the boss

**Definition.** You are accountable for what ships, not the agent. Treat it like a fast, tireless, overconfident junior colleague: give clear tasks, expect it to be wrong sometimes, and ask hard questions.

**What that looks like.**
- *Ask for evidence:* "Show me the test that proves this." "What did you run?" "What did you not check?"
- *Question the plan before the code:* "What could go wrong with this approach?" "What is the simplest version?"
- *Do not accept "done"*: ask for the command output.
- *Keep scope tight:* agents love to add extras. Say what is out of scope.

**Analogy.** A site manager who signs off the building. The contractors do the work, but the manager's name is on the certificate.

**Common mistake.** Treating confident language as correctness. Agents write "I have fixed the bug" whether or not they have.

### AGENTS.md: short, with links to detail

**Definition.** `AGENTS.md` is a plain Markdown file at the root of a repo that tells any coding agent what it needs to know: how to build and test, the rules, and where to find more. Claude Code reads `CLAUDE.md`; a one-line `CLAUDE.md` containing `@AGENTS.md` makes it read the same file.

**Progressive disclosure.** Keep the file **short** (a screen or two) because it is loaded into the context on every run, and every line competes with the task. Put the always-needed rules inside, and put detail in other files that the agent opens **only when relevant**, linked from `AGENTS.md` ("Testing conventions: docs/testing.md").

```markdown
## Commands
- Test: `python -m pytest -q`
- Full check: `python scripts/verify.py`
## Rules
- Run the full check before saying a task is done.
## More detail (read when needed)
- Layout: docs/architecture.md
```

**Analogy.** A new starter's one-page welcome sheet that points to the handbook, instead of handing them the whole handbook on day one.

**Common mistake.** A 500-line `AGENTS.md` of every preference you have ever had. The agent follows less of it, and it costs tokens on every call (Topic 3).

### Working practices

**`/clear` often.** Context fills up and gets noisy (Topic 2's context engineering). Between unrelated pieces of work, clear it so the agent starts fresh with only `AGENTS.md` and what it reads.

**A plan in phases, with success criteria.** Before code, ask for a plan: small phases, each ending in something you can check ("Phase 1 is done when `filter_tickets` exists and these tests pass"). Review and edit the plan, then approve it.

**Frequent commits.** Commit after each phase that works. A commit is a save point: if phase three goes wrong you throw it away and keep phases one and two.

**The repo is the memory.** After `/clear` the agent remembers nothing but what is on disk. So write down decisions in files (`AGENTS.md`, `docs/`, the plan, commit messages). Tests are the best memory of all: they remember what the code must do.

**Analogy.** A climber placing anchors. Each phase is an anchor; a fall costs you one pitch, not the mountain.

**Common mistake.** One giant session, one giant request, one giant commit at the end. When it breaks you cannot tell where.

### Permission modes

**Definition.** A coding agent can read, edit and run commands on your computer. A **permission mode** sets how much it may do without asking. In Claude Code the modes are:

| Mode | The agent may... | Use it when |
|------|------------------|-------------|
| **Manual** (default) | Do nothing risky without asking you first | You are learning, or the task is sensitive |
| **Accept edits** | Edit files freely; still asks before running commands | You trust the plan and will review the diff |
| **Plan** | Only read and plan. It cannot change anything | Start of every non-trivial task |
| **Auto** | Act on its own, with a safety layer that blocks clearly risky steps | A well-tested project, with your checks in place |
| **Bypass** | Do anything with no prompts | Only inside a disposable sandbox or container, never on a machine with data you care about |

**Analogy.** A new employee's access: first week, they ask before everything; later they work on their own; nobody gets the master key to the building on day one.

**Rule of thumb.** The more autonomy, the more you need the checks of 4.9 (tests, hooks) and a way to undo (git). Autonomy without guardrails is how an agent deletes the wrong folder.

**Common mistake.** Reaching for bypass because the prompts are annoying. Fix the prompts (allow specific safe commands) instead.

### MCP: using someone else's tools

**Definition.** The **Model Context Protocol (MCP)** is a standard way to plug a tool server into an agent, so you do not write the tools yourself. The agent discovers the server's tools and calls them, as in Topic 2's tool calling, but the tools live in a separate program someone else maintains.

**Example: Playwright.** The Playwright MCP server lets an agent control a real browser: open a page, click, read what is on screen. The agent can then start your app and *check its own work* instead of guessing.

```json
{ "mcpServers": { "playwright": { "command": "npx", "args": ["@playwright/mcp@latest"] } } }
```

**Analogy.** USB for tools. Any device that follows the standard plugs into any computer.

**Safety.** An MCP server is code running on your machine, and its tool outputs enter the agent's context (Topic 2: outputs are untrusted text). Use servers from sources you trust, and keep the agent's permissions tight.

**Common mistake.** Installing many MCP servers "just in case". Each adds tool descriptions to the context. Add what the task needs.

### The ADLC

**Definition.** The **ADLC** is the agent development lifecycle: the practice of building software when agents are part of the process. It covers two things that use the same habits:
1. **Building code *with* agents:** this lab (a coding agent writes your app).
2. **Building *agents*:** Topic 2 (you wrote one).

It is a loop like the older software lifecycle: plan, build, test, review, ship, observe, improve. What changes is that a non-human does much of the typing, so the *checks* and the *humans* carry more weight.

**Analogy.** Moving from hand-building cars to running a factory with robots. You do less welding and far more quality control.

**Common mistake.** Skipping the lifecycle because the agent is fast. Speed makes bad code arrive faster.

### Harness, Harden, Humans

**Definition.** Three pillars for doing the ADLC safely.

| Pillar | Question | In this lab |
|--------|----------|-------------|
| **Harness** | Does the agent have a good platform? | `AGENTS.md`, permission mode, MCP, `/clear`, plan mode |
| **Harden** | Do automated checks catch its mistakes? | `ruff` (lint), `mypy` (types), `pytest` (tests), a **hook** that runs them |
| **Humans** | Are accountable people in the loop? | You approve the plan, read the diff, own the commit |

**Hooks.** A **hook** is a command the harness runs automatically at a point in the agent's life. In Claude Code a `Stop` hook runs when the agent thinks it is finished. If your command exits with code **2**, the agent is **blocked from stopping** and your command's error output goes back to it. So "run lint, types and tests, and exit 2 if any fail" means the agent *cannot* finish with failing checks. This is Topic 2's lesson again: the rule is enforced by code, not requested in the prompt.

```json
{ "hooks": { "Stop": [ { "hooks": [ { "type": "command",
    "command": "python \"$CLAUDE_PROJECT_DIR/scripts/verify.py\"" } ] } ] } }
```

(Without Claude Code, the same gate works as a script the agent is told to run, with you running it before every commit.)

**Analogy.** A factory line: the robots (harness) do the work, the inspection station (harden) rejects bad parts automatically, and a named person (humans) signs off the shipment.

**Common mistake.** A gate with no teeth, or one so noisy people disable it. Keep it fast and meaningful. Also guard against loops: the lab's script exits 0 if the harness says it has already blocked once.

### Review the code, even when tests pass

**Definition.** Passing tests tell you the code does what the tests check. They do not tell you the tests check the right things, or that the code is safe, readable and in scope. A human reads the diff.

**What to look for.**
- *Security:* user input put into HTML or SQL without escaping; secrets in code.
- *Weak tests:* tests that cannot fail, check implementation details or were edited to pass.
- *Scope creep:* changes nobody asked for.
- *Over-engineering:* a framework where ten lines would do.
- *Silent changes:* deleted tests, loosened types, disabled lint rules.

**How.** Read `git diff` for each phase, ask the agent to explain anything you do not follow, and write down what you would change. The lab's `REVIEW.md` makes you do it.

**Analogy.** An editor reading a draft. The spell-checker (tests) passes it; the editor still finds the paragraph that is wrong.

**Common mistake.** Reading only the summary the agent writes. The summary describes what it meant to do.

### The FDE role

**Definition.** A **forward deployed engineer (FDE)** is a customer-facing AI engineer: they work with a customer on the customer's real problem, build and deploy a working solution, and stay with it. It is what we used to call an AI solutions architect.

**Three disciplines** (you need all three, in different amounts at different times):

| Discipline | What it is | This week |
|-----------|------------|-----------|
| **AI Engineering** | Building with models and agents | Topics 1, 2 and 5 |
| **AI Architecture** | Choosing models, structure, cost and risk | Topics 3 and 4 |
| **Forward Deployed Engineering** | Working inside the customer's context to deliver | The brief in the challenge |

**Two kinds of experience** that make someone good at it:
1. **Solving business problems:** finding the customer's real need, setting success measures and accepting trade-offs.
2. **Delivering to customers:** shipping, handling security reviews, training users and supporting the result in the field.

**Analogy.** A doctor who visits the patient's home: expert knowledge, plus the judgement to fit the treatment to that household.

**How the week maps.** You can call a model (1), build an agent with a harness (2), choose a model on evidence and price it (3), decide local versus hosted (4) and direct a coding agent responsibly (5). An FDE does all of it for a particular customer, and explains the trade-offs in plain words. The challenge is to write that explanation.

**Common mistake.** Thinking the job is only the technology. Most failures in the field are about the problem, the data, the people or the process.

## Worked example: adding a filter to a small web app

Starting point: `ticketdesk`, a tiny app that lists 36 support tickets on a web page. Goal: let users filter by category and by text, show how many tickets match, and reject unknown categories with HTTP 400.

1. **Prepare the repo.** `git init`, commit the starter. Create `AGENTS.md` (19 lines): commands, five rules, two links.
2. **Plan mode.** Start the agent in plan mode: "Plan this feature in three phases with success criteria. Do not write code." It proposes: Phase 1 `filter_tickets` in `store.py`, Phase 2 the form and count in `web.py`, Phase 3 hardening. You edit Phase 2 to add the 400 response, then approve.
3. **Phase 1.** Switch to accept-edits. The agent writes `filter_tickets` and five tests. It runs `pytest`: green. You read the diff and commit `Phase 1: filter_tickets ...`. Then `/clear`.
4. **Phase 2.** The agent reads `AGENTS.md` and `docs/architecture.md` (fresh context), adds the filter form, the "N tickets" count and the 400. You commit `Phase 2: ...`. `/clear`.
5. **Look at it for real.** With the Playwright MCP server configured, the agent starts the server, opens the page, selects "bug" and reports what it sees: "10 tickets shown." It was not just trusting its tests.
6. **Phase 3: harden.** Add `ruff` and `mypy` config, a `scripts/verify.py` that runs lint, types and tests and exits 2 on failure, and a `Stop` hook that runs it. Prove it: add a failing test and watch the agent get blocked with the error.
7. **Review.** Read the whole diff. You find the first draft interpolated the search text into the HTML without escaping (a security hole), an empty category string raised an error when "All" was selected, and two tests checked HTML attribute order. You write these in `REVIEW.md`, have them fixed, and commit.

Five decisions made it work: a short instructions file, a plan you approved, small commits, a gate that cannot be skipped, and a human who read the diff.

## Glossary

| Term | Meaning |
|------|---------|
| Coding agent | An agent whose tools read, edit and run code in a repository. |
| IDE / extension / terminal | The three forms of coding agent. |
| Harness vs model | The code around the model, and the model inside it. |
| Be the boss | You are accountable: demand evidence, do not accept "done". |
| `AGENTS.md` | A short file telling agents how to work in a repo. |
| Progressive disclosure | Short instructions up front; detail in linked files read when needed. |
| `/clear` | Reset the agent's context between pieces of work. |
| Phase | A small step of a plan, ending in something checkable. |
| Success criteria | The specific checks that say a phase is done. |
| Permission mode | How much the agent may do without asking. |
| MCP | Model Context Protocol: a standard for plugging tool servers into agents. |
| Playwright | A tool (and MCP server) that controls a real browser. |
| ADLC | Agent development lifecycle: building with and building agents. |
| Harness, Harden, Humans | The platform, the automated checks and the accountable people. |
| Lint / type check | Automatic checks for style and bug patterns / for wrong types. |
| Hook | A command the harness runs at a set point; exit code 2 on `Stop` blocks finishing. |
| FDE | Forward deployed engineer: a customer-facing AI engineer. |
| AI Engineering / AI Architecture / FDE (discipline) | Building; designing and choosing; delivering in the customer's context. |

## Quick check

1. In "Claude Code with Claude Opus 5.5", which part is the harness and which the model? *(Claude Code is the harness; Opus 5.5 is the model.)*
2. Why keep `AGENTS.md` short? *(It is loaded into context every run and competes with the task; put detail in linked files.)*
3. What do `/clear` and frequent commits have in common? *(Both make the repo, not the chat, the memory, and both limit the damage of a bad phase.)*
4. Which permission mode for the first step of a new, risky task? *(Plan mode: read and plan only.)*
5. When is bypass mode acceptable? *(Only in a disposable sandbox with nothing you care about.)*
6. What does a `Stop` hook that exits 2 do? *(Blocks the agent from finishing and returns the error output to it.)*
7. Tests pass. Why still read the diff? *(Tests check only what they check: security holes, weak tests, scope creep and deleted tests can all still pass.)*
8. Name the three FDE disciplines and the two kinds of experience. *(AI Engineering, AI Architecture, Forward Deployed Engineering; solving business problems and delivering to customers.)*

## Further reading

- Claude Code docs: permission modes, hooks and MCP (docs.claude.com).
- OpenCode (opencode.ai): the free route and OpenCode Zen.
- AGENTS.md (agents.md): the convention and examples.
- Playwright MCP on GitHub (microsoft/playwright-mcp).
- Anthropic: *Building effective agents*.
<!-- /body -->

### Section: Lab 5: Coding agents and the ADLC
starts: 2027-01-16T19:00:00.000Z
ends: 2027-01-16T20:30:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Hands-on practice for the capstone.
<!-- /description -->
<!-- body -->
**Lab folder:** `aCourses/course1-code/topics/05-coding-agents-adlc/notes-assistant` (run commands from `starter/` unless a step says otherwise).

**Time:** 60-90 minutes. **Cost:** free with OpenCode and a free model, or a little Claude usage. Builds on the retrieval app from `course-code/03_rag-assistant` and Lab 3.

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
<!-- /body -->

## Module: Build the capstone from scratch
<!-- description -->
Put the five topics together: build helpdesk with a coding agent, check it, then add a GUI.
<!-- /description -->
objectives:
- Plan the build in four phases with checks.
- Build each module to its specification and pass the checker.
- Run it on a real model and record what you measured.
- Review the code and write a one-page brief.
- Optionally add a Gradio GUI that reuses your modules.
<!-- body -->
You have used it and learned each part. Now write it. The specification is in the lecture; the workshop is the lab.
<!-- /body -->
<!-- reflection -->
Answer in 2-3 sentences each:
1. Point to one line of your code for each of the five topics.
2. Which of the two real-model findings would a customer notice first, and what did you add to catch it?
3. Which three things did you not understand in the capstone tour, and how would you explain them now?
<!-- /reflection -->

### Section: Lecture: From empty starter to working service
starts: 2027-01-20T19:00:00.000Z
ends: 2027-01-20T20:00:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
The plan and the specification.
<!-- /description -->
part-title: The plan
<!-- body -->
## You have seen the end. Now build it from an empty starter

| Phase | Files | Done when | Topics |
|-------|-------|-----------|--------|
| 1 | `retrieval.py`, `answer.py`, `memory.py` | An unknown question makes no model call; chat remembers, then forgets | 1, 3, 4 |
| 2 | `tools.py`, `agent.py` | `17 * 43` gives 731; code is refused; the loop stops at its limit | 2 |
| 3 | `evaluate.py`, `cli.py`, `__main__.py` | `eval` beats the baseline; `--model` changes the model | 3, 4 |
| 4 | `AGENTS.md`, `docs/`, `scripts/verify.py`, hook, `REVIEW.md`, `FDE_BRIEF.md` | A failing test blocks the agent | 5 |

Write the plan yourself before you ask a coding agent for one, then compare.

## Setup
Install `setup/requirements.txt` from `aCourses`. Copy `starter/` to `~/helpdesk`, then `git init`, `git add -A`, `git commit -m "Initial helpdesk"` and `python -m pytest -q` (1 passed).

The model is set by `LLM_MODEL`, `LLM_BASE_URL` and `LLM_API_KEY` (default: Ollama, `llama3.2`), from the environment or a `.env` in the folder you run from. `LLM_BASE_URL=openai` uses OpenAI. `LLM_MOCK=1` uses the fake model. These are not the labs' `LAB_MOCK` and `OPENAI_MODEL`.

`helpdesk/llm.py` and `data/` are provided: do not edit them.
<!-- /body -->

#### Part: The specification
<!-- body -->
## What you build (names and signatures are checked)
All modules are in `helpdesk/`.

- **`retrieval.py`**: `load_chunks() -> list[str]` (one per paragraph of `data/notes.md`) and `retrieve(question, chunks) -> list[str]`, best first, **empty if nothing is relevant**.
- **`answer.py`**: `Answer(rationale, answer, confidence)`, confidence `high|medium|low`. `answer_question(question, llm, chunks) -> (Answer, chunks_used)`. Nothing retrieved: answer `"I don't know."` and do not call the model. Otherwise call `llm.chat(messages, json_mode=True)` with a user message of the form `Context:\n...\n\nQuestion: ...`, validate, and retry once if invalid.
- **`memory.py`**: `Conversation(llm, max_messages=6)` with `ask(text) -> str` and `history` (never longer than `max_messages`).
- **`tools.py`**: `calculator(expression) -> str` (only `+ - * /` and brackets), `run_tool(name, arguments_json) -> str`, and tool specs named `calculator` (argument `expression`) and `search_notes` (argument `query`). Every failure returns text starting `Error:`.
- **`agent.py`**: `run_agent(task, llm, max_steps=5)` returning `answer`, `tool_calls` (list of dicts with `name`) and `stopped_by_limit`. Use `assistant_message` and `tool_message` from `llm.py`.
- **`evaluate.py`**: `load_golden()` and `evaluate(llm, golden, price_in=0.0, price_out=0.0) -> dict` with `n`, `accuracy`, `baseline_accuracy` (question alone, no context), `input_tokens`, `output_tokens` (the answers with context only), `cost_per_1000` (prices are per million tokens), `avg_seconds`, `wrong`.
- **`cli.py`, `__main__.py`**: the four commands, with global `--model` and `--base-url`. The first output line names the model.
- **Project files**: short `AGENTS.md` linking to `docs/`; ruff and strict mypy; `scripts/verify.py` (exit 2 on failure) with a `Stop` hook; `REVIEW.md`; `docs/MODEL_CHOICE.md` with your measured numbers; a one-page `FDE_BRIEF.md`.
<!-- /body -->

### Section: Lab: Capstone workshop
starts: 2027-01-23T19:00:00.000Z
ends: 2027-01-23T20:30:00.000Z
late-join-minutes: 30
linger-minutes: 30
<!-- description -->
Build, check, review, and the Gradio bonus.
<!-- /description -->
part-title: Build and check
<!-- body -->
**Folder:** `aCourses/course1-code/capstone`. Start from `starter/`, copied to `~/helpdesk`. Delete or ignore `~/helpdesk-demo`: do not copy from it.

## How to work
As in Lab 5. Plan in four phases: (1) retrieval, answers and memory, (2) tools and agent, (3) evaluation and CLI, (4) harden and document. One phase per commit (`Phase N: ...`), read each diff, `/clear` between phases, add at least eight tests. Build against `LLM_MOCK=1`, then run `eval` and `agent` with a real model and write down what happened.

## Findings from running the reference on local models
- `llama3.2` **wrote its calculator call as plain text**, so no tool ran and the "answer" was JSON-like text. `llama3.1:8b` called the tool properly.
- `llama3.1:8b` searched the notes, then answered the reset-link question with general advice ("30 minutes is a common duration") instead of stating the team's rule.
- Both scored 8/8 on `eval`, which shows neither problem. What would you add to the harness and to the test set?

## Verification
From this folder: `python check.py ~/helpdesk`. The reference: `python check.py solution` (`solution/build_reference.py <empty folder>` builds it as a git repo).

## Cleanup and cost
The fake and local models cost nothing. Never commit `.env` or keys.
<!-- /body -->

#### Part: Bonus: a web GUI
<!-- body -->
## Bonus: a web GUI with Gradio
Do this after `check.py` passes. It puts the four things your service does into tabs: Ask, Agent, Chat and Evaluate.

```
pip install "gradio>=6,<7"
cd ~/helpdesk
python -m helpdesk.gui
```

Ask your coding agent for `helpdesk/gui.py` as a new phase. The one exception to "no new dependencies" is Gradio, so say so in `AGENTS.md`.

- `ask(question) -> str`, `agent(task) -> str`, `score() -> str`: the text shown on screen. The agent tab also lists its tool calls.
- `chat(message, history) -> (history, "")`: history is a list of `{"role", "content"}` kept in `gr.State`, so two browser sessions do not share memory.
- `build_app() -> gr.Blocks`.
- The GUI calls your modules; it does not repeat their logic. A failing model shows as `Error: ...` on screen.
- Serve on `127.0.0.1` only, with no `share=True`: there is no login.

Check it from this folder: `python check_gui.py ~/helpdesk` (reference: `python check_gui.py solution`, code in `solution/bonus/`). To try without a model, set `LLM_MOCK=1`.

**Think about it:** which of your protections still hold if you put this on a shared network, and which are missing?
<!-- /body -->
