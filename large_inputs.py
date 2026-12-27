"""Extra experiment with larger inputs: matrices 64x64, 50,000 elements."""
import csv
from workloads.array_traversal import generate_array_trace
from workloads.linked_list import generate_linked_list_trace
from workloads.matrix_multiplication import generate_matrix_trace
from workloads.search import generate_search_trace
from controlled_experiments import run_experiment, RESULTS_FOLDER

generate_array_trace(50000, "array_50000.txt")
generate_linked_list_trace(50000, "linked_list_50000.txt")
generate_matrix_trace(64, "ijk")
generate_matrix_trace(64, "ikj")
generate_search_trace(50000, "linear")
generate_search_trace(50000, "binary")

TRACES = ["array_50000", "linked_list_50000", "matrix_ijk_64",
          "matrix_ikj_64", "linear_search_50000", "binary_search_50000"]

# (name, capacity, block size, associativity, policy)
CONFIGS = [("Baseline", 512, 32, 2, "LRU"),
           ("1024 B", 1024, 32, 2, "LRU"),
           ("64 B block", 512, 64, 2, "LRU"),
           ("4-way", 512, 32, 4, "LRU"),
           ("FIFO", 512, 32, 2, "FIFO"),
           ("Random", 512, 32, 2, "RANDOM")]

with open(RESULTS_FOLDER / "large_input_results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Workload", "Configuration", "Cache_Capacity", "Block_Size",
                     "Associativity", "Replacement_Policy", "Total_Accesses",
                     "Hits", "Misses", "Hit_Rate", "Miss_Rate"])
    for trace in TRACES:
        for name, *config in CONFIGS:
            s = run_experiment(trace + ".txt", *config)
            writer.writerow([trace, name, *config, s["total_accesses"], s["hits"],
                             s["misses"], s["hit_rate"], s["miss_rate"]])
            print(f"{trace:22}{name:12}{s['total_accesses']:>9}{s['hit_rate']*100:8.2f}%")