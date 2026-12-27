import csv
from pathlib import Path
import matplotlib.pyplot as plt

RESULTS = Path(__file__).resolve().parent / "results"
TRACES = ["array_100", "array_1000", "linked_list_100", "linked_list_1000",
          "matrix_ijk_8", "matrix_ikj_8", "matrix_ijk_16", "matrix_ikj_16",
          "linear_search_100", "linear_search_1000",
          "binary_search_100", "binary_search_1000"]

with open(RESULTS / "cache_experiments.csv") as file:
    data = {(r["Workload"][:-4], r["Cache_Capacity"], r["Block_Size"],
             r["Associativity"], r["Replacement_Policy"]): float(r["Hit_Rate"]) * 100
            for r in csv.DictReader(file)}

# Baseline: 512 B capacity, 32 B blocks, 2-way, LRU
BASE = ["512", "32", "2", "LRU"]


def graph(position, values, labels, filename):
    height = 0.8 / len(values)
    plt.figure(figsize=(8, 8))

    for n, (value, label) in enumerate(zip(values, labels)):
        config = BASE.copy()
        config[position] = value
        rates = [data[(trace, *config)] for trace in TRACES]
        plt.barh([i + n * height for i in range(len(TRACES))], rates,
                 height=height, label=label)

    middle = height * (len(values) - 1) / 2
    plt.yticks([i + middle for i in range(len(TRACES))], TRACES)
    plt.gca().invert_yaxis()
    plt.xlim(0, 100)
    plt.xlabel("Hit rate (%)")
    plt.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=len(values))
    plt.tight_layout()
    plt.savefig(RESULTS / filename, dpi=200)
    plt.close()
    print("Graph saved:", filename)


graph(0, ["256", "512", "1024"], ["256 B", "512 B", "1024 B"], "report_capacity.png")
graph(1, ["16", "32", "64"], ["16 B", "32 B", "64 B"], "report_block_size.png")
graph(2, ["direct", "2", "4", "8", "fully"],
      ["Direct", "2-way", "4-way", "8-way", "Fully"], "report_associativity.png")
graph(3, ["LRU", "FIFO", "RANDOM"], ["LRU", "FIFO", "Random"], "report_replacement.png")