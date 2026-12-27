
from pathlib import Path
import csv

from cache.cache_simulator import CacheSimulator


PROJECT_FOLDER = Path(__file__).resolve().parent
TRACE_FOLDER = PROJECT_FOLDER / "traces"
RESULTS_FOLDER = PROJECT_FOLDER / "results"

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


CAPACITIES = [256, 512, 1024]
BLOCK_SIZES = [16, 32, 64]

ASSOCIATIVITIES = ["direct", 2, 4, 8, "fully"]

POLICIES = ["LRU", "FIFO", "RANDOM"]


def run_experiment(trace_filename, capacity, block_size,
                   associativity, policy):

    simulator = CacheSimulator(
        cache_capacity=capacity,
        block_size=block_size,
        associativity=associativity,
        replacement_policy=policy
    )

    trace_path = TRACE_FOLDER / trace_filename

    with open(trace_path, "r") as file:

        for line in file:

            parts = line.strip().split()

            if len(parts) != 2:
                continue

            operation = parts[0]
            address = int(parts[1], 16)

            simulator.access(address, operation)

    stats = simulator.get_statistics()

    return stats


def main():

    csv_path = RESULTS_FOLDER / "cache_experiments.csv"

    total_experiments = 0

    with open(csv_path, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Workload",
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

        for trace_filename in TRACE_FILES:

            trace_path = TRACE_FOLDER / trace_filename

            if not trace_path.exists():
                print("Missing trace:", trace_filename)
                continue

            for capacity in CAPACITIES:

                for block_size in BLOCK_SIZES:

                    total_lines = capacity // block_size

                    for associativity in ASSOCIATIVITIES:

                        if associativity == "direct":
                            ways = 1

                        elif associativity == "fully":
                            ways = total_lines

                        else:
                            ways = associativity

                        # Skip invalid configurations
                        if total_lines % ways != 0:
                            continue

                        # Direct-mapped caches do not need
                        # configurable replacement policies
                        if associativity == "direct":
                            policies = ["LRU"]
                        else:
                            policies = POLICIES

                        for policy in policies:

                            stats = run_experiment(
                                trace_filename,
                                capacity,
                                block_size,
                                associativity,
                                policy
                            )

                            writer.writerow([
                                trace_filename,
                                capacity,
                                block_size,
                                associativity,
                                policy,
                                stats["total_accesses"],
                                stats["hits"],
                                stats["misses"],
                                stats["hit_rate"],
                                stats["miss_rate"]
                            ])

                            total_experiments += 1

    print("\nEXPERIMENTS COMPLETED")
    print("------------------------------")
    print("Total experiments:", total_experiments)
    print("CSV saved:", csv_path)


if __name__ == "__main__":
    main()
