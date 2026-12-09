"""Step 1: how much memory should each model need?"""
from common import MODELS, save


def estimate_gb(params_b: float, bits: int, overhead_gb: float = 0.5) -> float:
    return 0.0  # TODO: the Topic 4 memory formula


rows = [{**m, "estimate_gb": round(estimate_gb(m["params_b"], m["bits"]), 2)} for m in MODELS]
for r in rows:
    print(f"{r['tag']:20} about {r['estimate_gb']} GB")
save("step1.json", {"rows": rows})
