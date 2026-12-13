# Gauss-Jordan Method with Partial Pivoting
n = int(input("Enter number of variables: "))
A = []

print("Enter Augmented Matrix:")
for i in range(n):
    A.append(list(map(float, input().split())))

# Reduce matrix to diagonal form
for i in range(n):
    max_row = i

    for k in range(i+1, n):
        if abs(A[k][i]) > abs(A[max_row][i]):
            max_row = k

    A[i], A[max_row] = A[max_row], A[i]

    if abs(A[i][i]) < 1e-12:
        print("No unique solution")
        raise SystemExit

    pivot = A[i][i]

    for k in range(i, n+1):
        A[i][k] /= pivot

    for j in range(n):
        if j != i:
            factor = A[j][i]

            for k in range(i, n+1):
                A[j][k] -= factor * A[i][k]

print("Solution:")
for i in range(n):
    print(f"x{i+1} = {A[i][n]:.5f}")