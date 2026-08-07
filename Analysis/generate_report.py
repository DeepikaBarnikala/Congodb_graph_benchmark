import json
from pathlib import Path

RESULT_FILE = Path("results/benchmark_results.json")

def generate_report():
    if not RESULT_FILE.exists():
        print("No benchmark results found.")
        return

    with open(RESULT_FILE, "r") as f:
        results = json.load(f)

    print("\n========== BENCHMARK REPORT ==========\n")

    for db, info in results.items():
        print(f"Database : {db}")
        print(f"Status   : {info['status']}")
        print(f"Time     : {info['execution_time_seconds']} seconds")
        print("-" * 40)

if __name__ == "__main__":
    generate_report()