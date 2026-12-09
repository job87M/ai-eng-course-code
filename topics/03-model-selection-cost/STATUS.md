# Topic 3: Model selection and cost. Status

**Status: approved**

## Gate checklist (from plan.md section 4c)

- [x] Overview covers every PDF bullet: trade-off and Pareto front, benchmarks then your own test, labels and baseline, reasoning effort, false positive and false negative cost, accuracy then whole-task cost, token pricing (input, cached, output, reasoning as output), OpenRouter providers pinned with `order`.
- [x] `check.py` passes against the reference solution (run offline with `LAB_MOCK=1`, 16 checks).
- [x] `check.py` fails against the unmodified starter (6 problems reported, exit code 1).
- [x] Builds on Topics 1 and 2: the same tickets, extended from 12 to 36 with ids and 8 hard cases; same `common.py` and `LAB_MOCK` pattern.
- [ ] **Lab run end to end against the real OpenRouter API.** Not done: no `OPENROUTER_API_KEY` in the build environment. Only the offline mock run is verified, and the mock numbers are invented.
- [ ] **Prices and model slugs are placeholders** in `lab/*/models.json` (marked "not verified"). Verify against openrouter.ai/models before approval. The lab tells learners to refresh them, but the shipped defaults should be current.
- [ ] Facts to confirm on a live run: `reasoning: {"effort": "none"}` is accepted via `extra_body` (if not, use `{"enabled": false}` for none); `provider: {"order": [...], "allow_fallbacks": false}` pins as expected; `usage.completion_tokens` includes reasoning tokens; the chosen reasoning model really produces more output tokens at `high`.
- [ ] Not covered in code, by design: cached-input pricing and provider pinning are explained in the overview and available in `call_model` (`cached_tokens`, `provider_order`) but no step uses them. Say if you want a step for either.
- [ ] Approved by you.

## Review notes

(Add notes here. Set status to `approved` or `revise`.)
