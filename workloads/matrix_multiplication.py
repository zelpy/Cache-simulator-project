
from pathlib import Path


ELEMENT_SIZE = 4

BASE_A = 0x1000
BASE_B = 0x100000
BASE_C = 0x200000


def matrix_address(base, row, col, size):
    return base + ((row * size + col) * ELEMENT_SIZE)


def generate_matrix_trace(size, organization):

    # Create the same input matrices for both algorithms
    A = [[i + j for j in range(size)] for i in range(size)]
    B = [[i * j + 1 for j in range(size)] for i in range(size)]
    C = [[0 for j in range(size)] for i in range(size)]

    trace = []

    def record(operation, address):
        trace.append((operation, address))

    # Record initialization writes to matrix C
    for i in range(size):
        for j in range(size):
            address = matrix_address(BASE_C, i, j, size)
            record("W", address)

    # IJK loop organization
    if organization == "ijk":

        for i in range(size):
            for j in range(size):
                for k in range(size):

                    address_a = matrix_address(BASE_A, i, k, size)
                    address_b = matrix_address(BASE_B, k, j, size)
                    address_c = matrix_address(BASE_C, i, j, size)

                    record("R", address_a)
                    record("R", address_b)
                    record("R", address_c)

                    C[i][j] += A[i][k] * B[k][j]

                    record("W", address_c)

    # IKJ loop organization
    elif organization == "ikj":

        for i in range(size):
            for k in range(size):
                for j in range(size):

                    address_a = matrix_address(BASE_A, i, k, size)
                    address_b = matrix_address(BASE_B, k, j, size)
                    address_c = matrix_address(BASE_C, i, j, size)

                    record("R", address_a)
                    record("R", address_b)
                    record("R", address_c)

                    C[i][j] += A[i][k] * B[k][j]

                    record("W", address_c)

    else:
        raise ValueError("Unknown loop organization.")

    # Save trace file
    project_folder = Path(__file__).resolve().parent.parent
    trace_folder = project_folder / "traces"
    trace_folder.mkdir(exist_ok=True)

    filename = f"matrix_{organization}_{size}.txt"
    trace_path = trace_folder / filename

    with open(trace_path, "w") as file:
        for operation, address in trace:
            file.write(f"{operation} {address:#x}\n")

    print(f"\nMatrix Multiplication: {organization.upper()}")
    print(f"Matrix size: {size} x {size}")
    print(f"Total accesses: {len(trace)}")
    print(f"Result C[0][0]: {C[0][0]}")
    print(f"Trace saved: {trace_path}")


if __name__ == "__main__":

    for size in [8, 16]:

        generate_matrix_trace(size, "ijk")
        generate_matrix_trace(size, "ikj")
