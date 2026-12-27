
import csv
from pathlib import Path
from collections import defaultdict


PROJECT_FOLDER = Path(__file__).resolve().parent
CSV_FILE = PROJECT_FOLDER / "results" / "cache_experiments.csv"


results = defaultdict(list)

with open(CSV_FILE, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        workload = row["Workload"]

        results[workload].append({
            "capacity": row["Cache_Capacity"],
            "block": row["Block_Size"],
            "associativity": row["Associativity"],
            "policy": row["Replacement_Policy"],
            "hit_rate": float(row["Hit_Rate"]) * 100,
            "miss_rate": float(row["Miss_Rate"]) * 100
        })


print("\n========== WORKLOAD ANALYSIS ==========")

for workload, experiments in results.items():

    best = max(experiments, key=lambda x: x["hit_rate"])

    average = sum(
        item["hit_rate"] for item in experiments
    ) / len(experiments)

    print("\nWorkload:", workload)
    print("Experiments:", len(experiments))
    print(f"Average Hit Rate: {average:.2f}%")

    print("\nBest Configuration:")
    print("Capacity:", best["capacity"], "bytes")
    print("Block Size:", best["block"], "bytes")
    print("Associativity:", best["associativity"])
    print("Replacement:", best["policy"])
    print(f"Hit Rate: {best['hit_rate']:.2f}%")

print("\n=======================================")
