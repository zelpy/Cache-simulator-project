
import csv
from pathlib import Path
from collections import defaultdict


ROOT = Path(__file__).resolve().parent
CSV_FILE = ROOT / "results" / "cache_experiments.csv"

columns = [
    "Cache_Capacity",
    "Block_Size",
    "Associativity",
    "Replacement_Policy"
]

groups = {
    column: defaultdict(list)
    for column in columns
}

with open(CSV_FILE, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        hit_rate = float(row["Hit_Rate"]) * 100

        for column in columns:

            # Direct-mapped caches only run with LRU, so including
            # them would make the policy comparison unfair
            if (column == "Replacement_Policy"
                    and row["Associativity"] == "direct"):
                continue

            groups[column][row[column]].append(hit_rate)


for column in columns:

    print("\n" + "=" * 55)
    print("COMPARISON:", column)
    print("=" * 55)

    for value, rates in groups[column].items():

        average = sum(rates) / len(rates)

        print(
            f"{value:15} | "
            f"Average Hit Rate: {average:.2f}% "
            f"| Experiments: {len(rates)}"
        )
