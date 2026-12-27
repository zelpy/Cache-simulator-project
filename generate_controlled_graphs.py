
import csv
from pathlib import Path
from collections import defaultdict
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent

CSV_FILE = ROOT / "results" / "controlled_results.csv"
RESULTS_FOLDER = ROOT / "results"


data = []

with open(CSV_FILE, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        row["Hit_Rate"] = float(row["Hit_Rate"]) * 100
        data.append(row)


parameters = [
    "Capacity",
    "Block Size",
    "Associativity",
    "Replacement Policy"
]


def generate_graph(parameter):

    grouped = defaultdict(list)

    for row in data:

        if row["Parameter"] == parameter:

            if parameter == "Capacity":
                value = row["Cache_Capacity"]

            elif parameter == "Block Size":
                value = row["Block_Size"]

            elif parameter == "Associativity":
                value = row["Associativity"]

            else:
                value = row["Replacement_Policy"]

            grouped[value].append(row["Hit_Rate"])

    labels = list(grouped.keys())

    averages = [
        sum(grouped[label]) / len(grouped[label])
        for label in labels
    ]

    plt.figure(figsize=(9, 5))

    plt.bar(labels, averages)

    plt.title(f"Effect of {parameter} on Cache Hit Rate")
    plt.xlabel(parameter)
    plt.ylabel("Average Hit Rate (%)")

    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    filename = parameter.lower().replace(" ", "_") + "_controlled.png"

    plt.savefig(RESULTS_FOLDER / filename, dpi=300)
    plt.close()

    print("Graph saved:", filename)


for parameter in parameters:
    generate_graph(parameter)


print("\nAll controlled graphs generated successfully!")
