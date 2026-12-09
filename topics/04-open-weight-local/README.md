# Topic 4: Open-weight and local models

*Last verified: 2026-11-25. Model names, tags and tool versions change quickly. The lab keeps model tags in one file (`local_models.json`) that you check against the Ollama library before you run it.*

## 1. Why this matters

So far every model you used ran on someone else's computer and you paid per token. Sometimes that is wrong: the data cannot leave the building, the bill at volume is too high, you need to fine-tune the model, or the customer wants control over exactly which version runs. **Open-weight** models let you download the model and run it yourself. They are not free (you now pay for compute and for the person who keeps it running), and they are usually a step behind the best hosted models. An AI engineer needs to know how to size a model for a machine, run it, and compare it fairly against the hosted options with the test set you built in Topic 3.

## 2. Learning outcomes

After this topic you can:

1. Say what open-weight means, how it differs from open-source, and when running locally is and is not the right call.
2. Estimate the memory a model needs from its parameters and precision, and choose a model that fits a machine.
3. Explain dense versus mixture-of-experts (MoE) models, using "35B-A3B" as the example.
4. Explain quantization (and QAT), and measure what 4-bit versus 8-bit costs in accuracy and gains in memory and speed.
5. Run a model with Ollama and call it from Python by changing only the base URL.
6. Compare a local model against hosted ones on accuracy, speed and total cost, and write a recommendation.

## 3. Prerequisites

- **Topic 1:** the OpenAI-style API call. This topic reuses it unchanged except for one setting.
- **Topic 3:** the 36-ticket labelled test set, the baseline, and your results table. Step 4 reads your Topic 3 `step3.json`.
- **Setup:** [Ollama](https://ollama.com) installed and running (the lab tells you how), and 5 to 10 GB of free disk. No API key is needed for the local steps. `LAB_MOCK=1` works offline if you cannot install it.
- **Hardware:** a no-GPU laptop works. The lab has a **tiny profile** (about 1B parameters) for small machines.

## 4. Key concepts

### 4.1 Open-weight versus open-source

**Definition.** The **weights** are the billions of numbers that *are* the trained model. **Open-weight** means the lab lets you download them. **Open-source**, strictly, means more: also the training data and training code, plus a licence that lets you use and change them freely. Most "open" models are open-weight only, and some come with licence limits (for example on commercial use or very large companies). Read the licence.

**Analogy.** Open-weight is being given the finished cake and the right to eat it at home. Open-source is being given the recipe, the ingredient list and the kitchen plans too.

**Example.** You can download a Llama, Qwen, Gemma or gpt-oss model's weights and run them. You usually cannot reproduce how they were made, because the data is not published.

**Common mistake.** Saying "open-source" for anything downloadable, then discovering the licence forbids your customer's use.

### 4.2 Why run locally, and what you still pay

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

### 4.3 Sending data to the labs: a vendor security review

**Definition.** When you send data to OpenAI, Anthropic, Google or any platform, that is the same kind of decision as using any other vendor. It gets the same **security review**: where is data stored and for how long, is it used for training, who can see it, what certifications and contracts apply, and which country's law governs it.

**Why it matters here.** "Use a local model" is sometimes the answer to a security review, but not always the *only* answer. Many providers offer no-training terms, regional hosting and enterprise agreements. Local is the strongest answer when the data may not leave at all.

**Analogy.** Handing documents to a courier. A reputable courier with a contract may be fine. Some documents you never hand over.

**Common mistake.** Treating privacy as a reason to go local without asking the customer what their policy actually requires, or treating hosted APIs as private by default without reading the terms.

### 4.4 Dense versus mixture-of-experts (MoE)

**Definition.** A **dense** model uses every parameter for every token. An **MoE** model contains many specialist sub-networks ("experts") and, for each token, a router picks only a few. The name tells you both numbers: **35B-A3B** means 35 billion parameters in total, 3 billion **active** per token.

**What that buys and costs.**
- **Speed:** only 3B parameters are read per token, so it generates about as fast as a 3B dense model.
- **Memory:** every expert must be available, so **all 35B must fit in memory**. It needs a 35B-sized machine and runs at a 3B-sized speed.

**Analogy.** A hospital with 35 specialists on staff but only three seeing any given patient. It is fast for each patient, yet you still pay all 35 salaries and need the building for them.

**Example.** At 4-bit, 35B-A3B needs about 35 × 4 ÷ 8 = 17.5 GB for weights plus overhead, not the 1.5 GB of a 3B model. Step 1 shows this in a table.

**Common mistake.** Reading "A3B" and assuming it fits on a laptop that holds a 3B model.

### 4.5 Quantization and QAT

**Definition.** Weights are stored as numbers with a precision measured in **bits**. Full precision is 16 bits per weight. **Quantization** stores them with fewer bits (8 or 4), which shrinks the file and memory and usually speeds things up, because the machine moves fewer bytes per token. The price is some lost accuracy: **8-bit usually loses very little; 4-bit loses more**, and the loss is larger for small models and hard tasks.

**QAT** (quantization-aware training) trains the model knowing it will be squeezed, so a 4-bit QAT model loses less than a normal model quantized afterwards.

**Analogy.** Saving a photo as a smaller JPEG. A little compression is invisible; a lot shows. A photo made to be small from the start (QAT) holds up better.

**Example.** The same 3B model: about 6.4 GB at 16-bit, 3.2 GB at 8-bit, 1.6 GB at 4-bit (weights only). Step 3 measures real accuracy for the 4-bit and 8-bit builds on your tickets.

**Common mistake.** Assuming 4-bit is "the same model, smaller". Measure it on your task.

### 4.6 The memory formula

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

### 4.7 Distillation

**Definition.** **Distillation** trains a smaller **student** model to imitate a bigger **teacher** model's outputs. The student keeps much of the teacher's skill at a fraction of the size and cost.

**Analogy.** An apprentice who studies a master's finished work and learns to produce similar results, without needing the master's years of experience.

**Why it matters.** Many small open-weight models you can run on a laptop are distilled. Distillation is also why a small model can beat a much larger old one. Check licences: some providers forbid using their model's outputs to train a competitor.

**Common mistake.** Assuming a distilled model is as good as its teacher everywhere. It copies well on common tasks and loses on rare, hard ones.

### 4.8 File formats

**Definition.** The same weights can be stored in different formats for different tools.

| Format | What it is | Used by |
|--------|-----------|---------|
| **safetensors** | The standard safe, fast format for full-precision weights | Hugging Face, vLLM, training and fine-tuning |
| **GGUF** | One file with weights and metadata, built for quantized, local inference | Ollama, LM Studio, llama.cpp |
| **MLX** | Apple's format for its machine-learning framework | Macs with Apple silicon |

**Analogy.** The same song as FLAC (studio), MP3 (portable) and a format only one brand of player reads.

**In the lab.** The tags you pull (like `q4_K_M`, `q8_0`) are GGUF quantization labels: the number is the bit width.

**Common mistake.** Downloading a format your tool cannot load.

### 4.9 Running models: Ollama, LM Studio, vLLM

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

### 4.10 Hardware: memory decides what fits, bandwidth decides speed

**Memory (what fits).** The weights must live in fast memory: GPU memory (VRAM), or on Apple silicon the shared unified memory, or ordinary RAM if you have no GPU. If they do not fit, the model will not load, or it will spill to slower memory and crawl. This is why the formula in 4.6 comes first.

**Bandwidth (speed).** To produce each token the machine must read every *active* weight from memory. So speed is roughly limited by:

```
tokens per second  ≲  memory bandwidth  ÷  bytes read per token
```

A 3B model at 4-bit reads about 1.5 GB per token. At 100 GB/s that is at most about 66 tokens per second. At 8-bit it reads 3 GB, so about half as fast. That is why quantization speeds things up and why an MoE with 3B active runs like a 3B model.

**Analogy.** A library. Memory is the shelf space (what books fit). Bandwidth is how fast you can carry books to the desk (how quickly you can read).

**Tools.** `llmfit` is a community tool that scans your machine and suggests models that fit. It is optional in the lab; the formula is what you must understand.

**Common mistake.** Buying on one number. A machine with huge memory but low bandwidth runs big models, slowly. A fast one with little memory is stuck with small models.

## 5. Worked example: can this laptop replace the hosted model?

Goal: triage 1,000 tickets a day privately on a 16 GB laptop with no dedicated GPU. Follow the method:

1. **Budget.** Leave memory for the OS: about 8 GB for the model.
2. **Size it.** 3B at 4-bit: 3.2 × 4 ÷ 8 + 1 = about 2.6 GB (fits). 8B at 4-bit: 5.0 GB (fits). 14B at 4-bit: 8.0 GB (borderline). 35B-A3B at 4-bit: 18.5 GB (does not fit, even though it only uses 3B per token).
3. **Pull** a 3B build at 4-bit and 8-bit with Ollama and call both from Python with the Topic 1 code and a different base URL.
4. **Run the 36 tickets** on both. Example shape (mock numbers; yours will differ): 4-bit 0.81 accuracy at 0.34 s per ticket and 2.6 GB; 8-bit 0.83 at 0.53 s and 4.3 GB. 8-bit is a little better, but 4-bit is faster and smaller.
5. **Compare with hosted** from Topic 3: the best hosted model scored 0.97 (mock). The local model is about 14 points lower on this set.
6. **Price it.** Local tokens cost nothing, but machine time does: 0.34 s per ticket at an assumed $0.05 per hour is about $0.005 per 1,000 tickets, close to the cheapest hosted model.
7. **Decide.** If tickets contain data that must not leave, local is justified and you accept the accuracy gap (maybe adding a human check on low-confidence answers). If not, a small hosted model at a similar cost is more accurate. Write down the accuracy gap, the cost, and what would change your mind.

## 6. Glossary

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

## 7. Quick check

1. Is a model whose weights you can download but whose training data is secret open-weight or open-source? *(Open-weight.)*
2. A 14B model at 4-bit: roughly how much memory, before context? *(14 × 4 ÷ 8 = 7 GB.)*
3. "35B-A3B": how many parameters must fit in memory, and how many are used per token? *(35B must fit; 3B are used per token.)*
4. Why does 4-bit run faster than 8-bit on the same machine? *(Fewer bytes to read per token, and bandwidth limits speed.)*
5. Name two costs of running locally that a per-token price hides. *(Compute and electricity; admin time and upkeep.)*
6. What do you change in Topic 1's code to talk to Ollama? *(The base URL and the model name.)*
7. A customer says "use a local model for privacy". What do you ask first? *(What their policy actually requires: which data, and whether a hosted vendor with the right terms would pass their review.)*
8. Your estimate says 5 GB; Task Manager shows 4.9 GB. Is the formula wrong? *(No: within a few percent is good. The 20% tolerance exists because quantized files and context vary.)*

## 8. Further reading

- Ollama: library of models and quantization tags (ollama.com/library).
- Hugging Face docs on GGUF and safetensors.
- llama.cpp project, for how quantized local inference works.
- vLLM docs, for serving at scale.
- `llmfit` on GitHub, to scan your machine for models that fit.

## 9. Bridge

**Lab:** [`lab/LAB.md`](lab/LAB.md). You size models with the formula, run Ollama, call it from Python with only a new base URL, compare 4-bit and 8-bit, and put local next to the hosted results from Topic 3.

**Next topic (Coding agents and the ADLC)** needs from here: the comfort of running a model behind an OpenAI-compatible URL (coding agents such as OpenCode can use a local or free model through the same kind of endpoint), the habit of measuring before trusting, and the idea that the harness matters more than the model.
