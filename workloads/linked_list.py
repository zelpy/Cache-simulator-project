
from pathlib import Path
import random


BASE_ADDRESS = 0x10000
NODE_SIZE = 64
VALUE_OFFSET = 0
NEXT_OFFSET = 8


def generate_linked_list_trace(size, filename):

    # Generate scattered but reproducible memory addresses
    slots = list(range(size))
    random.Random(42).shuffle(slots)

    # Create actual linked-list nodes
    nodes = []

    for i in range(size):
        address = BASE_ADDRESS + slots[i] * NODE_SIZE

        node = {
            "value": i,
            "next": None,
            "address": address
        }

        nodes.append(node)

    # Connect nodes in their original logical order
    for i in range(size - 1):
        nodes[i]["next"] = nodes[i + 1]

    # Generate memory access trace by traversing the list
    trace = []
    current = nodes[0] if nodes else None
    total = 0

    while current is not None:

        # Read the node's value
        trace.append(("R", current["address"] + VALUE_OFFSET))
        total += current["value"]

        # Read the next pointer
        trace.append(("R", current["address"] + NEXT_OFFSET))

        current = current["next"]

    # Save trace
    project_folder = Path(__file__).resolve().parent.parent
    trace_folder = project_folder / "traces"
    trace_folder.mkdir(exist_ok=True)

    trace_path = trace_folder / filename

    with open(trace_path, "w") as file:
        for operation, address in trace:
            file.write(f"{operation} {address:#x}\n")

    print("\nWorkload: Linked List Traversal")
    print(f"Number of nodes: {size}")
    print(f"Total accesses: {len(trace)}")
    print(f"Linked list sum: {total}")
    print(f"Trace saved: {trace_path}")

if __name__ == "__main__":

    generate_linked_list_trace(100, "linked_list_100.txt")
    generate_linked_list_trace(1000, "linked_list_1000.txt")
