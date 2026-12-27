
import csv
from pathlib import Path

from cache.cache_simulator import CacheSimulator


ROOT = Path(__file__).resolve().parent
TRACE_FOLDER = ROOT / "traces"
RESULTS_FOLDER = ROOT / "results"

RESULTS_FOLDER.mkdir(exist_ok=True)

TRACE_FILES = [
    "array_100.txt",
    "array_1000.txt",
    "matrix_ijk_8.txt",
    "matrix_ikj_8.txt",
    "matrix_ijk_16.txt",
    "matrix_ikj_16.txt",
    "linked_list_100.txt",
    "linked_list_1000.txt",
    "linear_search_100.txt",
    "linear_search_1000.txt",
    "binary_search_100.txt",
    "binary_search_1000.txt"
]


def run_experiment(filename, capacity, block_size,
                   associativity, policy):

    simulator = CacheSimulator(
        cache_capacity=capacity,
        block_size=block_size,
        associativity=associativity,
        replacement_policy=policy
    )

    with open(TRACE_FOLDER / filename, "r") as file:

        for line in file:

            parts = line.strip().split()

            if len(parts) != 2:
                continue

            operation = parts[0]
            address = int(parts[1], 16)

            simulator.access(address, operation)

    return simulator.get_statistics()


def main():

    output_file = RESULTS_FOLDER / "controlled_results.csv"

    experiments = []

    # Experiment 1: Cache capacity
    for capacity in [256, 512, 1024]:

        experiments.append(
            ("Capacity", capacity, 32, 2, "LRU")
        )

    # Experiment 2: Block size
    for block_size in [16, 32, 64]:

        experiments.append(
            ("Block Size", 512, block_size, 2, "LRU")
        )

    # Experiment 3: Associativity
    for associativity in [1, 2, 4, 8]:

        experiments.append(
            ("Associativity", 512, 32, associativity, "LRU")
        )

    # Experiment 4: Replacement policy
    for policy in ["LRU", "FIFO", "RANDOM"]:

        experiments.append(
            ("Replacement Policy", 512, 32, 2, policy)
        )

    with open(output_file, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Workload",
            "Parameter",
            "Cache_Capacity",
            "Block_Size",
            "Associativity",
            "Replacement_Policy",
            "Total_Accesses",
            "Hits",
            "Misses",
            "Hit_Rate",
            "Miss_Rate"
        ])

        for filename in TRACE_FILES:

            for parameter, capacity, block, assoc, policy in experiments:

                # Convert 1-way associativity to direct mapped
                if parameter == "Associativity" and assoc == 1:
                    assoc = "direct"

                stats = run_experiment(
                    filename,
                    capacity,
                    block,
                    assoc,
                    policy
                )

                writer.writerow([
                    filename,
                    parameter,
                    capacity,
                    block,
                    assoc,
                    policy,
                    stats["total_accesses"],
                    stats["hits"],
                    stats["misses"],
                    stats["hit_rate"],
                    stats["miss_rate"]
                ])

    print("\nCONTROLLED EXPERIMENTS COMPLETED")
    print("--------------------------------")
    print("Total experiments:", len(TRACE_FILES) * len(experiments))
    print("CSV saved:", output_file)


if __name__ == "__main__":
    main()
