
from pathlib import Path


# Each integer occupies 4 bytes
ELEMENT_SIZE = 4

# Starting simulated memory address
BASE_ADDRESS = 0x1000


def generate_array_trace(size, filename):

    # Create an array containing actual data
    array = list(range(size))

    # Store generated memory accesses
    trace = []

    total = 0

    # Traverse the array from beginning to end
    for index in range(size):

        # Calculate the simulated byte address
        address = BASE_ADDRESS + (index * ELEMENT_SIZE)

        # Record a READ operation
        trace.append(("R", address))

        # Access the actual array element
        total += array[index]

    # Save the trace inside the traces folder
    project_folder = Path(__file__).resolve().parent.parent
    trace_folder = project_folder / "traces"
    trace_folder.mkdir(exist_ok=True)

    trace_path = trace_folder / filename

    with open(trace_path, "w") as file:

        for operation, address in trace:
            file.write(f"{operation} {address:#x}\n")

    print(f"\nWorkload: Array Traversal")
    print(f"Array size: {size}")
    print(f"Total accesses: {len(trace)}")
    print(f"Array sum: {total}")
    print(f"Trace saved: {trace_path}")


if __name__ == "__main__":

    # Generate traces for two input sizes
    generate_array_trace(100, "array_100.txt")

    generate_array_trace(1000, "array_1000.txt")
