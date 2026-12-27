
from pathlib import Path
import random


# Each integer occupies 4 bytes
ELEMENT_SIZE = 4

# Separate address ranges for each data structure
BASE_ARRAY = 0x300000
BASE_TARGETS = 0x400000
BASE_RESULTS = 0x500000

# Number of values searched for in each run
NUM_SEARCHES = 20


def element_address(base, index):
    return base + (index * ELEMENT_SIZE)


def linear_search(array, target, trace):

    for index in range(len(array)):

        # Read array[index]
        trace.append(("R", element_address(BASE_ARRAY, index)))

        if array[index] == target:
            return index

    return -1


def binary_search(array, target, trace):

    low = 0
    high = len(array) - 1

    while low <= high:

        middle = (low + high) // 2

        # Read array[middle]
        trace.append(("R", element_address(BASE_ARRAY, middle)))
        value = array[middle]

        if value == target:
            return middle

        if value < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


def generate_search_trace(size, algorithm):

    # Both algorithms use the same sorted array and the same targets
    array = [i * 2 for i in range(size)]
    targets = random.Random(42).choices(array, k=NUM_SEARCHES)
    results = [None] * NUM_SEARCHES

    if algorithm == "linear":
        search = linear_search
    elif algorithm == "binary":
        search = binary_search
    else:
        raise ValueError("Unknown search algorithm.")

    trace = []

    for i in range(NUM_SEARCHES):

        # Read the value to search for
        trace.append(("R", element_address(BASE_TARGETS, i)))

        results[i] = search(array, targets[i], trace)

        # Write the position that was found
        trace.append(("W", element_address(BASE_RESULTS, i)))

    # Save trace file
    project_folder = Path(__file__).resolve().parent.parent
    trace_folder = project_folder / "traces"
    trace_folder.mkdir(exist_ok=True)

    filename = f"{algorithm}_search_{size}.txt"
    trace_path = trace_folder / filename

    with open(trace_path, "w") as file:
        for operation, address in trace:
            file.write(f"{operation} {address:#x}\n")

    found = sum(array[r] == t for r, t in zip(results, targets))

    print(f"\nWorkload: {algorithm.capitalize()} Search")
    print(f"Array size: {size}")
    print(f"Searches: {NUM_SEARCHES}")
    print(f"Targets found correctly: {found}")
    print(f"Total accesses: {len(trace)}")
    print(f"Trace saved: {trace_path}")


if __name__ == "__main__":

    for size in [100, 1000]:

        generate_search_trace(size, "linear")
        generate_search_trace(size, "binary")
