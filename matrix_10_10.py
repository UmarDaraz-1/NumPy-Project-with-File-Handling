import numpy as np

def create_matrix(n=10):
    matrix = np.zeros((n, n), dtype=int)
    matrix[0] = np.arange(1, n+1)
    for r in range(1, n-1):
        matrix[r] = np.arange(1, n+1) + r*n
    matrix[-1] = matrix[0]
    return matrix
    

def swap_rows_if_same(matrix):
    if np.array_equal(matrix[0], matrix[-1]):
        matrix[[0, -1]] = matrix[[-1, 0]]
        print("\nFirst and last row were same → Swapped successfully!\n")
    else:
        print("\nFirst and last row are not same → No swap performed.\n")
    return matrix

def print_matrix(matrix):
    print(matrix)

matrix = create_matrix(10)
print("Before Swapping: ")
print_matrix(matrix)

matrix = swap_rows_if_same(matrix)
print("After Swapping: ")
print_matrix(matrix)