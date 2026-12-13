# Gaussian Elimination Method with Partial Pivoting
n = int(input("Enter number of variables: "))
A = []

print("Enter Augmented Matrix:")
for i in range(n):
    A.append(list(map(float, input().split())))

# Convert matrix into upper triangular form
for i in range(n):
    max_row = i

    for k in range(i+1, n):
        if abs(A[k][i]) > abs(A[max_row][i]):
            max_row = k

    A[i], A[max_row] = A[max_row], A[i]

    if abs(A[i][i]) < 1e-12:
        print("No unique solution")
        raise SystemExit

    for j in range(i+1, n):
        factor = A[j][i] / A[i][i]

        for k in range(i, n+1):
            A[j][k] -= factor * A[i][k]

# Back substitution
x = [0]*n
x[n-1] = A[n-1][n] / A[n-1][n-1]

for i in range(n-2, -1, -1):
    sum_val = 0

    for j in range(i+1, n):
        sum_val += A[i][j] * x[j]

    x[i] = (A[i][n] - sum_val) / A[i][i]

print("Solution:")
for i in range(n):
    print(f"x{i+1} = {x[i]}")