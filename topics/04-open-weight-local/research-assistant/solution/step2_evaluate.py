"""Step 2: validity, accuracy and speed of the assistant on each local model."""
from assistant import ask
from common import BASE_URL, MODELS, QUESTIONS, save

rows = []
for m in MODELS:
    replies = [(q, *ask(q["question"], m["tag"])) for q in QUESTIONS]
    seconds = round(sum(s for _, _, s in replies) / len(replies), 2)
    valid = sum(a is not None for _, a, _ in replies) / len(replies)
    accuracy = sum(a is not None and q["must_contain"].lower() in a.answer.lower() for q, a, _ in replies) / len(replies)
    rows.append({"model": m["tag"], "valid": valid, "accuracy": accuracy, "avg_seconds": seconds})
    print(f"{m['tag']:20} valid={valid:.2f} acc={accuracy:.2f} {seconds}s")

pick = min(rows, key=lambda r: (-r["accuracy"], r["avg_seconds"]))
recommendation = (f"Use {pick['model']}: accuracy {pick['accuracy']:.2f} at {pick['avg_seconds']} seconds per question. "
                  "I would use a hosted model if the task needed higher accuracy and the data were allowed to leave.")
save("step2.json", {"base_url": BASE_URL, "rows": rows, "pick": pick, "recommendation": recommendation})
