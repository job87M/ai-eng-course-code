# Topic 3: Model selection and cost

*Last verified: 2026-11-25. Model names and prices change often. The lab keeps prices in one file (`models.json`) that you refresh from OpenRouter before you run it. Nothing below is a current price.*

## 1. Why this matters

In Topic 2 you built an agent and used one default model for everything. That is fine for learning and wasteful for a customer. Models differ by a factor of fifty or more in price, and by seconds in speed, and the most expensive one is often not the best *for your task*. An AI engineer is paid to answer: "Which model should we use, and what will it cost to run?" with evidence, not a leaderboard screenshot or a guess. This topic gives you a repeatable method: shortlist, test on your own labelled data, compare against a baseline, turn tokens into money, and decide.

## 2. Learning outcomes

After this topic you can:

1. Place models on the intelligence, speed and cost trade-off and find the Pareto front.
2. Use public benchmarks to build a shortlist, then test the shortlist on a task of your own.
3. Score a model against labels and say whether it beats a simple baseline.
4. Turn token counts into the cost of a whole business task, including reasoning and cached tokens.
5. Decide whether reasoning effort paid for itself, with numbers.
6. Weigh false positives and false negatives by their cost to the business.
7. Explain why one model on OpenRouter can behave differently by provider, and pin one.

## 3. Prerequisites

- **Topic 1:** tokens (the unit of billing) and the labelled support tickets.
- **Topic 2:** the triage task. Measuring tokens and calls for an agent against a plain call was the first piece of this method.
- Setup: Topic 3 adds `matplotlib` and an **OpenRouter** key (one key reaches models from many labs). Re-run the install. `LAB_MOCK=1` still works offline.

## 4. Key concepts

### 4.1 The trade-off and the Pareto front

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

### 4.2 Benchmarks make the shortlist; your own test decides

**Definition.** Public benchmarks and comparison sites (for example Artificial Analysis) rate many models on intelligence, speed and price. Use them to narrow hundreds of models to three or four. Then test those on **your task**, because a benchmark measures someone else's questions.

**Analogy.** A university ranking helps you shortlist schools. It does not tell you whether *you* will like the course.

**Why not trust benchmarks alone.**
- They measure general skills, not your tickets, your tone, your labels.
- Models can be tuned toward well-known benchmarks.
- Speed and price on a benchmark site may not match the provider you will actually use.

**Common mistake.** Spending a week choosing from leaderboards and zero hours labelling thirty of your own examples. The thirty examples are worth more.

### 4.3 Your own test: labels, a metric and a baseline

**Definition.** A **labelled test set** is a list of real inputs with the right answer written next to each. **Accuracy** is the share the model gets right. A **baseline** is the dumbest sensible strategy, and every model must beat it, or it is not doing the task.

**The simplest baseline:** always answer the most common class. In the lab, 12 of 36 tickets are `billing`, so "always billing" scores 12 ÷ 36 = 0.333. A model at 0.40 is barely better than a coin with a bias.

**How big?** Thirty to fifty items is enough to rank models that differ a lot, and not enough to separate ones that differ by two points. Include **hard cases** (ambiguous tickets) on purpose. If every item is easy, every model scores 100% and you have learned nothing.

**Analogy.** A driving test with only straight roads proves nothing. Add the roundabout.

**Rules for a fair test.**
- Label the data **before** you look at model answers, or you will bend labels toward the model.
- Keep the instructions identical for every model, and use temperature 0 where you can.
- Look at the *wrong* answers, not only the score. Sometimes the label is the mistake.

**Common mistake.** Reporting "92% accurate" with no baseline and no sample size. Report both, and look at the errors.

### 4.4 Reasoning effort

**Definition.** Many models can "think" before answering (Topic 1, Trick 3). **Reasoning effort** is a dial, from none through low and medium to high, for how much thinking the model does. More thinking means more **reasoning tokens**, which are billed as **output tokens**, and more waiting.

**Analogy.** Telling a colleague "answer off the top of your head" versus "take an hour and check your working".

**What to expect.** Hard, multi-step problems often improve. Easy classification often does not, because the model already knows the answer. The only way to know is to measure the same model at two effort levels: accuracy gain on one side, extra tokens, extra cost and extra seconds on the other.

**A rule you can defend:** decide in advance what gain is worth what cost. The lab uses: "worth it if accuracy rises by at least 5 points and cost rises at most 5 times". Your customer may pick other numbers. The skill is to *have* a rule.

**Common mistake.** Switching on maximum reasoning "to be safe" and multiplying the bill by tens for no accuracy gain.

### 4.5 Mistakes cost differently

**Definition.** Accuracy counts every mistake the same. Businesses do not. A **false positive** is flagging something that is not there. A **false negative** is missing something that is. Their costs are usually unequal.

**Example.** A spam filter. A false positive hides a real email from your boss. A false negative lets one junk email through. The first costs far more. In ticket routing: a refund request filed as a feature request sits unanswered and the customer leaves; a bug filed under billing wastes one agent's minute.

**How to use it.** Write a **cost matrix**: for every (true label, predicted label) pair, the dollars lost. Multiply by the number of each mistake a model makes. The model with the lowest total *mistake cost* wins, which may not be the most accurate model. The lab challenge does this.

**Analogy.** A smoke alarm. A false alarm is annoying. A missed fire is catastrophic. Nobody tunes it for "accuracy".

**Common mistake.** Optimising accuracy when the business cares about one kind of error. Ask "which mistake hurts more, and by how much?" before you measure anything.

### 4.6 Price the whole business task: accuracy first, then cost

**Definition.** The right order is: first find the models that are *good enough* (accuracy against your bar and your baseline), then compare their **total cost to do the whole job**. Not "price per million tokens" in isolation, but "dollars for 10,000 tickets a day at this accuracy, including the cost of errors".

**Analogy.** Comparing delivery companies by the cost *per parcel that actually arrives*, not the sticker price per trip.

**Example.** A cheap model that is wrong 20% of the time may cost more overall if every error needs a human at $2. Add the cost of mistakes (4.5) to the cost of tokens.

**Common mistake.** Comparing sticker prices, or quoting the cost of one call and forgetting the volume.

### 4.7 Token pricing: input, cached input, output, reasoning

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

### 4.8 OpenRouter: one model, many providers

**Definition.** **OpenRouter** is a platform (Topic 1's middle layer) with one API and one key for models from many labs. For a given model, several **providers** may serve it, and they can differ in **price, speed and precision** (a provider may run a compressed, quantized copy to cut cost; Topic 4 explains this). So "model X" is not one product.

**Analogy.** Buying the same brand of coffee from three shops. The beans are the same, but the price, the freshness and how it is brewed differ.

**Pinning a provider.** You can tell OpenRouter which providers to use, in order, and forbid fallbacks:

```python
extra_body = {"provider": {"order": ["openai"], "allow_fallbacks": False}}
```

`call_model(..., provider_order=["openai"])` in the lab does this. Pin when your results must be repeatable, when you have a data policy, or when you saw one provider give worse answers.

**Common mistake.** Testing on whichever provider answered, then deploying through another and being surprised by the difference. Record which provider ran each test.

## 5. Worked example: picking a ticket-triage model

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
7. **Decide.** The small model gives 0.944 for about a cent per 1,000 tickets. The larger model adds 2.8 points for twenty times the price. Unless a missed refund is very costly (4.5), pick the small model, and write down what would change your mind: prices, volume, or the error costs.

Every sentence in that recommendation cites a number. That is the standard.

## 6. Glossary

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

## 7. Quick check

1. Model P scores 0.90 at $0.30 per 1,000; model Q scores 0.88 at $0.50. Which is dominated? *(Q: P is more accurate and cheaper.)*
2. Your test set is 70% one class and a model scores 72%. Is that good? *(No. Always answering the majority class gives 70%.)*
3. Why include ambiguous tickets in the test set? *(Easy ones are solved by every model, so they cannot separate them.)*
4. What are reasoning tokens billed as? *(Output tokens.)*
5. High effort took accuracy from 0.81 to 0.82 and tripled the cost. Keep it on? *(Probably not; a one-point gain on a thirty-item test is within noise and costs three times as much.)*
6. Why can the most accurate model be the wrong choice? *(Its extra cost may exceed the cost of the extra mistakes it avoids, or errors may matter unequally.)*
7. A cheap provider on OpenRouter gives worse answers than another provider of the same model. Likely cause, and the fix? *(Different precision or settings. Pin the provider that tested well.)*
8. Name two reasons not to rely only on a leaderboard. *(It tests other people's questions; models can be tuned for it; speed and price depend on the provider.)*

## 8. Further reading

- Artificial Analysis (artificialanalysis.ai): model comparisons on intelligence, speed and price.
- OpenRouter docs: *Provider routing* and *Reasoning tokens* (openrouter.ai/docs).
- Your provider's pricing page, for input, cached input and output rates.

## 9. Bridge

**Lab:** [`lab/LAB.md`](lab/LAB.md). You extend the ticket set to 36, compute the baseline, run four models, turn tokens into cost, draw the Pareto chart, test reasoning effort, and write a recommendation that cites numbers.

**Next topic (Open-weight and local models)** needs from here: the 36-ticket test set and the results table. In Topic 4 you run a model on your own machine and re-run the same test set to compare local accuracy and cost against the hosted models, and you will see why OpenRouter providers differ in precision.
