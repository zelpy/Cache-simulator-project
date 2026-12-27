
import argparse
from pathlib import Path
from cache.cache_simulator import CacheSimulator


# Locate the project folders
PROJECT_FOLDER = Path(__file__).resolve().parent
TRACE_FOLDER = PROJECT_FOLDER / "traces"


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

# Larger traces, created by running large_inputs.py
LARGE_TRACE_FILES = [
    "array_50000.txt",
    "linked_list_50000.txt",
    "matrix_ijk_64.txt",
    "matrix_ikj_64.txt",
    "linear_search_50000.txt",
    "binary_search_50000.txt"
]


def parse_associativity(value):

    # "direct" and "fully" are names, anything else is a number of ways
    if value in ["direct", "fully"]:
        return value

    return int(value)


def run_trace(filename, capacity=256, block_size=16,
              associativity="direct", policy="LRU"):

    trace_path = TRACE_FOLDER / filename

    print("\n" + "=" * 55)
    print("WORKLOAD:", filename)
    print("=" * 55)

    # Create a cache simulator
    simulator = CacheSimulator(
        cache_capacity=capacity,
        block_size=block_size,
        associativity=associativity,
        replacement_policy=policy
    )

    # Read the generated trace
    with open(trace_path, "r") as file:

        for line in file:

            parts = line.strip().split()

            if len(parts) != 2:
                continue

            operation = parts[0]
            address = int(parts[1], 16)

            # Send memory access to cache simulator
            simulator.access(address, operation)

    # Display results
    stats = simulator.get_statistics()

    if associativity == "direct":
        organization = "Direct Mapped"
    elif associativity == "fully":
        organization = "Fully Associative"
    else:
        organization = f"{associativity}-Way Set Associative"

    print("Cache Capacity:", capacity, "bytes")
    print("Block Size:", block_size, "bytes")
    print("Organization:", organization)
    print("Replacement Policy:", policy)

    print("\nCACHE STATISTICS")
    print("-" * 35)

    print("Total Accesses:", stats["total_accesses"])
    print("Cache Hits:", stats["hits"])
    print("Cache Misses:", stats["misses"])

    print(f"Hit Rate: {stats['hit_rate'] * 100:.2f}%")
    print(f"Miss Rate: {stats['miss_rate'] * 100:.2f}%")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Cache simulator")

    parser.add_argument("--workload", choices=TRACE_FILES + LARGE_TRACE_FILES,
                        help="trace to run (default: the 12 main traces)")
    parser.add_argument("--capacity", type=int, default=256,
                        help="cache capacity in bytes")
    parser.add_argument("--block-size", type=int, default=16,
                        help="block size in bytes")
    parser.add_argument("--associativity", type=parse_associativity,
                        default="direct",
                        help="direct, fully, or number of ways (2, 4, 8)")
    parser.add_argument("--policy", type=str.upper, default="LRU",
                        choices=["LRU", "FIFO", "RANDOM"],
                        help="replacement policy")

    args = parser.parse_args()

    # Check the configuration before running any trace
    try:
        CacheSimulator(args.capacity, args.block_size,
                       args.associativity, args.policy)
    except ValueError as error:
        parser.error(str(error))

    if args.workload:
        filenames = [args.workload]
    else:
        filenames = TRACE_FILES

    for filename in filenames:

        if not (TRACE_FOLDER / filename).exists():
            parser.error(f"trace {filename} not found. "
                         "Run python large_inputs.py to create the larger "
                         "traces, or the workload programs for the others.")

    for filename in filenames:
        run_trace(filename, args.capacity, args.block_size,
                  args.associativity, args.policy)
