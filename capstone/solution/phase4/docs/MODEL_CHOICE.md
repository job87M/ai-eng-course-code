# Model choice

Measured with the reference code on one machine, with Ollama, one run each, 8 questions.

| Model | Accuracy | Closed-book baseline | Seconds per question | Agent used the calculator |
|---|---|---|---|---|
| llama3.2 | 1.00 | 0.12 | 8.2 | No: it wrote the tool call as plain text |
| llama3.1:8b | 1.00 | 0.00 | 24.4 | Yes (answered 731) |

Local runs have no token charge (962 and 259 tokens for llama3.2, 882 and 237 for llama3.1:8b); the machine is not free.

Decision: llama3.2 for `ask`, because it was as accurate and about three times faster. llama3.1:8b for `agent`,
because llama3.2 did not make a usable tool call. No hosted model was measured.

What would change it: a larger set of real questions. Eight easy questions cannot separate the two on accuracy.
