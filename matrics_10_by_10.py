
import numpy as np 


def generate_matrix(size=10):
    np.random.seed(10)

    matrix = np.random.randint(1, 101, size=(size, size))
    return matrix

def print_matrix(matrix):
    print(matrix)

def main():
    matrix_size = 10
    matrix = generate_matrix(matrix_size) 
    print(f"{matrix_size}x{matrix_size} Matrix:")
    print_matrix(matrix)

if __name__ == "__main__":
    main()

