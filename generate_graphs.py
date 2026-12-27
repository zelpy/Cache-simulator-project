
import csv
from pathlib import Path
import matplotlib.pyplot as plt


PROJECT_FOLDER = Path(__file__).resolve().parent
CSV_FILE = PROJECT_FOLDER / "results" / "cache_experiments.csv"
RESULTS_FOLDER = PROJECT_FOLDER / "results"


data = []

with open(CSV_FILE, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["Hit_Rate"] = float(row["Hit_Rate"])
        data.append(row)


def average_by(column, exclude_direct=False):

    groups = {}

    for row in data:

        if exclude_direct and row["Associativity"] == "direct":
            continue

        key = row[column]

        groups.setdefault(key, []).append(row["Hit_Rate"])

    return {
        key: sum(values) / len(values) * 100
        for key, values in groups.items()
    }


def create_graph(column, title, filename, exclude_direct=False):

    averages = average_by(column, exclude_direct)

    labels = list(averages.keys())
    values = list(averages.values())

    plt.figure(figsize=(9, 5))

    plt.bar(labels, values)

    plt.title(title)
    plt.xlabel(column.replace("_", " "))
    plt.ylabel("Average Hit Rate (%)")

    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(RESULTS_FOLDER / filename, dpi=300)
    plt.close()

    print("Graph saved:", filename)


create_graph(
    "Cache_Capacity",
    "Effect of Cache Capacity on Hit Rate",
    "capacity_graph.png"
)

create_graph(
    "Block_Size",
    "Effect of Block Size on Hit Rate",
    "block_size_graph.png"
)

create_graph(
    "Associativity",
    "Effect of Associativity on Hit Rate",
    "associativity_graph.png"
)

create_graph(
    "Replacement_Policy",
    "Effect of Replacement Policy on Hit Rate",
    "replacement_graph.png",
    exclude_direct=True
)


print("\nAll graphs generated successfully!")
