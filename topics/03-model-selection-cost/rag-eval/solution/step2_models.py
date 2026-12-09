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
        accuracy = sum(passes(r["answer"], g) for r, g in zip(replies, GOLDEN)) / len(GOLDEN)
        cost = tokens_in / 1e6 * m["price_in"] + tokens_out / 1e6 * m["price_out"]
        cost_per_1000 = cost / len(GOLDEN) * 1000
        row = {"model": m["slug"], "mode": mode, "accuracy": accuracy, "input_tokens": tokens_in,
               "output_tokens": tokens_out, "cost_per_1000": cost_per_1000,
               "avg_seconds": round(sum(r["seconds"] for r in replies) / len(replies), 2)}
        rows.append(row)
        print(f"{m['slug']:35} {mode:12} acc={accuracy:.2f} ${cost_per_1000:.4f}/1000 {row['avg_seconds']}s")

rag_rows = [r for r in rows if r["mode"] == "rag"]
pick = min(rag_rows, key=lambda r: (-r["accuracy"], r["cost_per_1000"]))
recommendation = (f"Use {pick['model']} with retrieval: accuracy {pick['accuracy']:.2f} at "
                  f"${pick['cost_per_1000']:.4f} per 1,000 questions. I would change my mind if a larger "
                  "golden set from real users showed another model clearly ahead.")
save("step2.json", {"rows": rows, "pick": pick, "recommendation": recommendation})
