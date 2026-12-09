"""Step 1: test retrieval on its own. If the right text is not retrieved, no model can save you."""
from common import GOLDEN, NOTES, embed, passes, save
from rag import build_index, retrieve

CONFIGS = [(100, 0), (300, 50), (600, 100)]  # (chunk size, overlap)
TOP_K = 2

question_vectors = embed([g["question"] for g in GOLDEN])
rows = []
for size, overlap in CONFIGS:
    index = build_index(NOTES, size, overlap)
    contexts = ["\n\n".join(retrieve(index, v, TOP_K)) for v in question_vectors]
    # TODO: hits = how many contexts contain everything their golden item needs (use passes).
    hits = 0
    chars = round(sum(map(len, contexts)) / len(contexts))
    rows.append({"size": size, "overlap": overlap, "hit_rate": hits / len(GOLDEN), "context_chars": chars})
    print(f"size={size:4} overlap={overlap:3} hit_rate={hits / len(GOLDEN):.2f} context_chars={chars}")

# TODO: best = the row with the highest hit_rate; break ties with the smallest context_chars.
best = rows[0]
save("step1.json", {"rows": rows, "best": best, "top_k": TOP_K, "questions": len(GOLDEN)})
