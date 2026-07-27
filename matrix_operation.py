
def read_matrix(label, rows, cols):

    print(f"Enter the {label} ({rows} x {cols}) — one row per line:")
    matrix = []

    for i in range(1, rows + 1):
        while True:
            raw = input(f"  Enter row {i}: ").strip().split()

            if len(raw) != cols:
                print(f"  Error: Expected {cols} value(s). Try again.")
                continue

            try:
                row = [float(x) for x in raw]
                matrix.append(row)
                break
            except ValueError:
                print("  Error: All values must be numbers. Try again.")

    return matrix


def display_matrix(matrix):

    col_width = 0
    for row in matrix:
        for val in row:
            formatted = format_val(val)
            if len(formatted) > col_width:
                col_width = len(formatted)

    for row in matrix:
        print("  " + "  ".join(format_val(v).rjust(col_width) for v in row))


def format_val(value):

    if value == int(value):
        return str(int(value))
    return f"{value:.2f}"


def transpose(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    result = []
    for c in range(cols):
        new_row = []
        for r in range(rows):
            new_row.append(matrix[r][c])
        result.append(new_row)

    return result



def add_matrices(a, b):
    rows = len(a)
    cols = len(a[0])

    result = []
    for r in range(rows):
        new_row = []
        for c in range(cols):
            new_row.append(a[r][c] + b[r][c])
        result.append(new_row)

    return result



def multiply_matrices(a, b):
    m = len(a)
    n = len(a[0])
    p = len(b[0])


    result = []
    for r in range(m):
        result.append([0] * p)

    for r in range(m):
        for c in range(p):
            total = 0
            for k in range(n):
                total += a[r][k] * b[k][c]
            result[r][c] = total

    return result


print("=" * 50)
print("PART A — Matrix Transpose")
print("=" * 50)

rows_a = int(input("Enter number of rows   : "))
cols_a = int(input("Enter number of columns: "))

matrix_a = read_matrix("matrix", rows_a, cols_a)

print("\nOriginal Matrix:")
display_matrix(matrix_a)

print("\nTransposed Matrix:")
display_matrix(transpose(matrix_a))


print()
print("=" * 50)
print("PART B — Matrix Addition")
print("=" * 50)

rows_b = int(input("Enter number of rows   : "))
cols_b = int(input("Enter number of columns: "))

matrix_b1 = read_matrix("first matrix",  rows_b, cols_b)
matrix_b2 = read_matrix("second matrix", rows_b, cols_b)

print("\nMatrix 1:")
display_matrix(matrix_b1)

print("\nMatrix 2:")
display_matrix(matrix_b2)

print("\nSum (Matrix 1 + Matrix 2):")
display_matrix(add_matrices(matrix_b1, matrix_b2))


print()
print("=" * 50)
print("PART C — Matrix Multiplication")
print("=" * 50)

m = int(input("Enter rows    for Matrix A        : "))
n = int(input("Enter columns for Matrix A (= rows for Matrix B): "))
p = int(input("Enter columns for Matrix B        : "))

matrix_c1 = read_matrix("Matrix A", m, n)
matrix_c2 = read_matrix("Matrix B", n, p)

print("\nMatrix A:")
display_matrix(matrix_c1)

print("\nMatrix B:")
display_matrix(matrix_c2)

print("\nProduct (A × B):")
display_matrix(multiply_matrices(matrix_c1, matrix_c2))