# Topic 1: LLMs

*Last verified: 2026-11-23. Model names and prices change fast; check the provider's models page if a name below no longer works.*

## 1. Why this matters

Every AI system you will build sits on a large language model (LLM). If you do not know what a model actually does (it predicts the next chunk of text, one chunk at a time, with no memory), you will be surprised by its failures and pay for things you did not need. This topic gives you the mental model and the first working code: call a model, understand why it forgets, count what you are billed for, and get answers back in a shape your program can use.

## 2. Learning outcomes

After this topic you can:

1. Name the three layers (model, platform, product) and say which one you are using.
2. Explain the six tricks that turn a text predictor into a chat assistant.
3. Show that a model call is stateless, and give a chat "memory" by resending history.
4. Count tokens and say how close you are to the context window.
5. Get a validated, typed answer from a model with a Pydantic class, rationale first.
6. Read a METR time-horizon claim without over- or under-believing it.

## 3. Prerequisites

- A terminal and basic Python (functions, dicts, classes).
- Setup from [`setup/README.md`](../../../setup/README.md): Python 3.11+, an OpenAI API key (or `LAB_MOCK=1` for the offline fake).
- No earlier topics.

## 4. Key concepts

### 4.1 Three layers: model, platform, product

**Definition.** The word "ChatGPT" hides three different things.

| Layer | What it is | Examples |
|-------|-----------|----------|
| **Model** | The trained neural network: weights that turn text into more text. | GPT, Claude |
| **Platform** | The service that hosts models and gives you an API, billing and limits. | OpenAI API, OpenRouter, Amazon Bedrock |
| **Product** | An app built on a model that adds a UI, memory, tools and rules. | ChatGPT, Claude Code |

**Analogy.** Model = engine, platform = the fuel station and road network, product = the car you drive.

**Example.** The same model can be reached through different platforms. OpenRouter and Bedrock both serve models from several labs, each at its own price and speed. A product like Claude Code is a *harness* around a model, which is the main idea of Topic 2.

**Common mistake.** Saying "the model can browse the web" or "the model remembers me". Usually the *product* does that, using the model plus extra code. When something works in the product but not in your API call, the missing piece is often the layer you did not build.

### 4.2 Six tricks from GPT to ChatGPT

A raw model only continues text. Six ideas, stacked, turn it into the assistant you know.

**Trick 1: Autoregression.** *Definition:* the model predicts the next token, appends it, and repeats, so a whole reply is thousands of tiny predictions. *Analogy:* phone autocomplete, applied to its own output. *Mistake:* thinking the model "has the answer and types it out". It builds the answer as it goes, which is why order matters (see 4.6).

**Trick 2: Chat.** *Definition:* train the model on conversations, written as a list of messages with roles (`system`/instructions, `user`, `assistant`). The model learns to continue as the assistant. *Analogy:* a script with speaker labels; the model plays one character. *Mistake:* believing roles are separate "agents". It is one text stream with labels.

**Trick 3: Reasoning.** *Definition:* train the model to write out intermediate steps before the final answer. The extra tokens are thinking space, so hard problems improve. Many APIs expose a "reasoning effort" setting. *Analogy:* showing your work on a maths test. *Mistake:* using maximum reasoning for everything. It costs time and tokens, and on easy tasks it often does not help (Topic 3 measures this).

**Trick 4: The illusion of memory.** *Definition:* the model is **stateless**. Each call starts fresh. What feels like memory is your program sending the whole conversation again. *Analogy:* a colleague with amnesia who is handed the meeting notes before every question. *Mistake:* assuming the API "remembers" earlier calls. You prove otherwise in the lab.

**Trick 5: Context.** *Definition:* everything the model sees in one call (instructions, history, documents you paste in) is its **context**. It can only use what is in there, and there is a size limit (4.4). *Analogy:* a desk of fixed size; anything not on the desk does not exist for the model. *Mistake:* expecting it to know your private data or last week's chat. Put it in the context or it is not there.

**Trick 6: Tools.** *Definition:* let the model emit a structured request ("call `get_weather` with `city=Paris`"). Your code runs the tool and sends the result back in. *Analogy:* a manager who can only talk, handing tasks to staff who do things. *Mistake:* thinking the model executes code or searches. Your code does. Tools are the doorway to Topic 2.

```
text predictor  -> + chat format -> + reasoning -> + resend history -> + context -> + tools
 (autoregression)    (assistant)    (thinks first)   (looks like memory)  (what it sees)  (can act)
```

### 4.3 Stateless calls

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

### 4.4 Tokens and the context window

**Token.** A chunk of text, often a few letters. Common words are one token; rare words split into pieces (`antidisestablishmentarianism` becomes about 6 with the encoding used in the lab). A rough rule for English: 1 token is about 4 characters, or 3/4 of a word.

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

### 4.5 Structured outputs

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

**Why rationale first.** Because of autoregression (4.2), the model writes fields in the order you declare them. With `rationale` first, it writes its reasoning, *then* the label, so the label can use the reasoning. With `category` first, it commits to an answer and then explains what it already decided, which is justification rather than reasoning. On easy examples the difference is small; on ambiguous ones it can matter. The lab measures it on a small set. Treat a tiny sample as a hint, not proof.

**Analogy.** A form where "show your working" comes above "final answer" versus below it.

**Common mistakes.** Declaring the answer first. Letting the type be a free `str` when only four values are valid (use `Literal` or an `Enum`). Trusting the result without any checks: the shape is guaranteed, the correctness is not.

### 4.6 Reading the METR time horizon

**What it is.** METR is an independent research group. Its **time horizon** is the length of a software task, measured in how long a skilled human takes, that a model completes successfully **50% of the time**. "A 2-hour horizon" means: on tasks that take a human about 2 hours, the model succeeds about half the time.

**Why it is useful.** It turns benchmark scores into something you can reason about (hours of work) and shows a trend. METR's Time Horizon 1.1 update (January 2026) reported the horizon doubling about every 131 days since 2023, versus about 7 months in their first 2025 paper. Check [metr.org/time-horizons](https://metr.org/time-horizons/) for the current chart.

**How not to misread it.**
- 50% success is not reliable. For a task you will rely on, you want far higher success, which is a shorter horizon (METR also reports an 80% horizon).
- Tasks are mostly software, machine learning and cybersecurity. It does not tell you about your customer's workflow.
- It is a measurement on a task suite, not a promise. Test on your own task (Topic 3).

**Analogy.** A runner's 50%-of-the-time distance: useful for comparing runners, not for deciding who you trust to carry a package.

## 5. Worked example: a support-ticket triage call

Goal: label an incoming ticket, cheaply and in a form code can use. Walk-through of what the lab does at small scale:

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

## 6. Glossary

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

## 7. Quick check

1. Which layer is Claude Code: model, platform or product? *(Product. It is a harness around a model.)*
2. You call the API twice; the second call asks "What did I just say?" Why does it fail? *(Stateless: the first call is not in the second call's input.)*
3. Your prompt is 3,000 tokens and the window is 4,000. What limits the answer? *(Input plus output share the window, so about 1,000 tokens remain.)*
4. Why can resending history get expensive? *(Input tokens are billed on every call, and history grows each turn.)*
5. Why declare `rationale` before `category`? *(Autoregression: the model reasons first and then decides, so the label can use the reasoning.)*
6. A model has a 4-hour 50% time horizon. Can you trust it with a 4-hour task? *(Not by itself: it fails about half the time, and the task suite may not match yours.)*
7. Does a Pydantic schema guarantee the model's answer is correct? *(No. It guarantees shape, not truth. Score it against labels.)*

## 8. Further reading

- OpenAI docs: Responses API and Structured Outputs (developers.openai.com).
- METR: [Task-completion time horizons of frontier AI models](https://metr.org/time-horizons/) 
and the paper *Measuring AI Ability to Complete Long Tasks* (arXiv 2503.14499).
- `tiktoken` on GitHub, for how tokenizers split text.

## 9. Bridge

**Lab:** [`lab/LAB.md`](lab/LAB.md). You make a first call, prove statelessness, count tokens, and classify tickets with a schema.

**Next topic (Agents and harnesses)** needs three things from here: a model call you trust, the idea that context is everything the model sees, and Trick 6, tools. An agent is a model, tools and a loop that keeps feeding context back in.
