# Topic 1: LLMs. Status

**Status: approved**

## Gate checklist (from plan.md section 4c)

- [x] Overview covers every PDF bullet: three layers, six tricks, stateless, tokens and context window, structured outputs (Pydantic, rationale first), METR time horizon.
- [x] `check.py` passes against the reference solution (run offline with `LAB_MOCK=1`).
- [x] `check.py` fails against the unmodified starter (3 problems reported, exit code 1).
- [ ] **Lab run end to end against the real OpenAI API.** Not done: no `OPENAI_API_KEY` was available in the build environment. Only the offline mock run is verified. Needs your run (or a key) before approval.
- [ ] Facts to confirm on a live run: default model `gpt-6-luna` accepts `responses.parse` with a Pydantic `text_format`, and the `o200k_base` token count is within tolerance of `usage.input_tokens`.
- [ ] Approved by you.

## Review notes
the lab should build on previous so we have a consistency  
(Add notes here. Set status to `approved` or `revise`.)
