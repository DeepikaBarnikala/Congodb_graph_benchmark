import json
import time
from pathlib import Path
from bench.adapters import GraphAdapter, DATABASES

RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True)

def run_benchmark():
    results = {}

    for db in DATABASES:
        adapter = GraphAdapter(db)

        print(f"\n===== Benchmarking {db} =====")

        start = time.time()
        adapter.connect()
        adapter.load()
        adapter.create_indexes()
        adapter.traversal()
        adapter.lookup()
        adapter.aggregation()
        adapter.mixed_workload()
        end = time.time()

        results[db] = {
            "status": "Completed (placeholder)",
            "execution_time_seconds": round(end - start, 2)
        }

    output_file = RESULTS_DIR / "benchmark_results.json"

    with open(output_file, "w") as f:
        json.dump(results, f, indent=4)

    print("\nBenchmark completed.")
    print(f"Results saved to {output_file}")

if __name__ == "__main__":
    run_benchmark()