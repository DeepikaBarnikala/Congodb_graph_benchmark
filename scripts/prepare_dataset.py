import os
import random
import json
from pathlib import Path

DATA_DIR = Path("data")
SAMPLE_DIR = DATA_DIR / "soc-pokec-sample"

def prepare_dataset(target_edges=200000, seed=42):
    random.seed(seed)

    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

    stats = {
        "dataset": "SNAP soc-Pokec",
        "target_edges": target_edges,
        "seed": seed,
        "status": "Dataset preparation placeholder"
    }

    with open(SAMPLE_DIR / "stats.json", "w") as f:
        json.dump(stats, f, indent=4)

    print("Dataset folder prepared successfully.")
    print("Statistics saved to:", SAMPLE_DIR / "stats.json")

if __name__ == "__main__":
    prepare_dataset()