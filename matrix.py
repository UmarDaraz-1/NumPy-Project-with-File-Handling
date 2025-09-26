import numpy as np

def create_matrix(n=10):
    """Create n x n matrix using NumPy with same first and last row."""
    matrix = np.zeros((n, n), dtype=int)

    # First row = 1 to n
    matrix[0] = np.arange(1, n+1)

    # Middle rows = different numbers
    for r in range(1, n-1):
        matrix[r] = np.arange(1, n+1) + r*n

    # Last row = same as first
    matrix[-1] = matrix[0]

    return matrix

def swap_rows_if_same(matrix):
    """Swap first and last row if they are the same."""
    if np.array_equal(matrix[0], matrix[-1]):
        matrix[[0, -1]] = matrix[[-1, 0]]   # NumPy row swap
        print("\nFirst and last row were same → Swapped successfully!\n")
    else:
        print("\nFirst and last row are not same → No swap performed.\n")
    return matrix

def print_matrix(matrix):
    """Pretty print matrix."""
    print(matrix)


# --- Main Program ---
matrix = create_matrix(10)

print("Before Swapping:")
print_matrix(matrix)

matrix = swap_rows_if_same(matrix)

print("After Swapping:")
print_matrix(matrix)
