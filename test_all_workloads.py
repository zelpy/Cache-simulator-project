
from pathlib import Path
from cache.cache_simulator import CacheSimulator

# Project trace folder
ROOT = Path(__file__).resolve().parent
TRACE_FOLDER = ROOT / "traces"

# All three workloads, with two input sizes
workloads = [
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



def test_workload(filename):

    print("\n" + "=" * 55)
    print("WORKLOAD:", filename)
    print("=" * 55)

    simulator = CacheSimulator(
        cache_capacity=256,
        block_size=16,
        associativity="direct",
        replacement_policy="LRU"
    )

    trace_path = TRACE_FOLDER / filename

    if not trace_path.exists():
        raise FileNotFoundError(f"Trace file not found: {trace_path}")

    with open(trace_path, "r") as file:

        for line_number, line in enumerate(file, start=1):

            parts = line.strip().split()

            if len(parts) != 2:
                raise ValueError(
                    f"Invalid trace format in {filename}, line {line_number}"
                )

            operation = parts[0]
            address = int(parts[1], 16)

            simulator.access(address, operation)

    stats = simulator.get_statistics()

    assert stats["total_accesses"] == stats["hits"] + stats["misses"]
    assert abs(stats["hit_rate"] + stats["miss_rate"] - 1) < 1e-9

    print("Total accesses:", stats["total_accesses"])
    print("Hits:", stats["hits"])
    print("Misses:", stats["misses"])
    print(f"Hit rate: {stats['hit_rate'] * 100:.2f}%")
    print(f"Miss rate: {stats['miss_rate'] * 100:.2f}%")

    print("Workload test PASSED!")

if __name__ == "__main__":

    for workload in workloads:
        test_workload(workload)

    print("\nALL WORKLOAD TESTS COMPLETED!")
