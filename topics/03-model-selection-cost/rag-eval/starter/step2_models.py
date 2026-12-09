"""Step 2: compare models, closed book (baseline) and with retrieved context."""
from common import GOLDEN, MODELS, NOTES, ask, embed, load, passes, save
from rag import build_index, retrieve

cfg = load("step1.json")
index = build_index(NOTES, cfg["best"]["size"], cfg["best"]["overlap"])
contexts = ["\n\n".join(retrieve(index, v, cfg["top_k"])) for v in embed([g["question"] for g in GOLDEN])]

rows = []
for m in MODELS:
    for mode in ("closed_book", "rag"):
        replies = [ask(m["slug"], g["question"], c if mode == "rag" else None) for g, c in zip(GOLDEN, contexts)]
        tokens_in = sum(r["input_tokens"] for r in replies)
        tokens_out = sum(r["output_tokens"] for r in replies)
        # TODO: accuracy (share of replies that pass), and the cost of 1,000 questions in dollars.
        #       Prices are per MILLION tokens.
        accuracy, cost_per_1000 = 0.0, 0.0
        row = {"model": m["slug"], "mode": mode, "accuracy": accuracy, "input_tokens": tokens_in,
               "output_tokens": tokens_out, "cost_per_1000": cost_per_1000,
               "avg_seconds": round(sum(r["seconds"] for r in replies) / len(replies), 2)}
        rows.append(row)
        print(f"{m['slug']:35} {mode:12} acc={accuracy:.2f} ${cost_per_1000:.4f}/1000 {row['avg_seconds']}s")

rag_rows = [r for r in rows if r["mode"] == "rag"]
# TODO: choose a row from rag_rows, and write a recommendation that quotes its accuracy
#       (2 decimals) and cost per 1,000 (4 decimals), and says what would change your mind.
pick, recommendation = None, ""
save("step2.json", {"rows": rows, "pick": pick, "recommendation": recommendation})
