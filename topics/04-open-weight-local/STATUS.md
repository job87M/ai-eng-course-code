# Topic 4: Open-weight and local models. Status

**Status: approved**

## Gate checklist (from plan.md section 4c)

- [x] Overview covers every PDF bullet: open-weight vs open-source, why local and what you still pay, vendor security review, dense vs MoE (35B-A3B), quantization and QAT, the memory formula, distillation, formats (safetensors, GGUF, MLX), Ollama / LM Studio / vLLM as OpenAI-compatible, memory and bandwidth, llmfit.
- [x] `check.py` passes against the reference solution (offline with `LAB_MOCK=1`, 13 checks).
- [x] `check.py` fails against the unmodified starter (7 problems reported, exit code 1).
- [x] Builds on earlier topics: the same 36 tickets and instructions as Topic 3, Step 4 reads your Topic 3 results, the Topic 1 client with only the base URL changed. (The plan said "re-run the Topic 2 test set"; the labelled test set is Topic 3's, so that is what is re-run.)
- [x] **Real local path verified, partly.** On the build machine, Ollama was running with `llama3.1:8b` already pulled. `local_call` and `measured_memory_gb` worked against it: valid labels on 6 tickets, and measured memory 4.92 GB against the formula's 5.0 GB (1.6% error). This found one real problem, now fixed: Ollama's `/api/ps` reported only 3.1 GB for that model (partial GPU offload), so `measured_memory_gb` now takes the larger of that and the model file size.
- [ ] **Lab not run end to end for real.** The default tags (`llama3.2:3b-instruct-q4_K_M` and `-q8_0`, and the 1B pair) were NOT pulled or run, because that is a multi-GB download on your machine. Only the mock run covers the full four steps. Please check the tags exist on ollama.com/library and run it, or tell me to pull them here.
- [ ] Facts to confirm on a real run: the tag names; that 4-bit really is faster and smaller than 8-bit for these models on your hardware; that both builds beat the 0.333 baseline; the estimate stays within 20% for both builds (the 8B test says it should, but 3B models have a larger share of non-quantized layers, so the 4-bit estimate may run low).
- [ ] Speed on a modest machine: the 8B test took about 6.5 s per ticket on a laptop with a 4 GB GPU and partial offload, so a full 36-ticket run of two builds can take several minutes. LAB.md warns about this; the tiny profile is the fallback.
- [ ] Approved by you.

## Review notes

(Add notes here. Set status to `approved` or `revise`.)
