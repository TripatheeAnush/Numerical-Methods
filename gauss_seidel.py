# Gauss-Seidel Iteration Method
import numpy as np

n = int(input("Enter the order of main matrix: "))
a = np.zeros((n, n))

print("Enter the elements of the main matrix:")
for i in range(n):
    for j in range(n):
        a[i][j] = float(input())

b = np.zeros(n)
print("Enter the side matrix elements:")

for i in range(n):
    b[i] = float(input())

e = 0.0001
x = np.zeros(n)
max_iterations = 10000

# Update variables using the latest values
for iteration in range(max_iterations):
    old_x = x.copy()

    for i in range(n):
        if a[i][i] == 0:
            print("Mathematical error: zero diagonal element.")
            raise SystemExit

        s = b[i]

        for j in range(n):
            if j != i:
                s -= a[i][j] * x[j]

        x[i] = s / a[i][i]

    if np.max(np.abs(x - old_x)) < e:
        break
else:
    print("Not convergent within the maximum number of iterations.")

print("\nSolution:")
for i in range(n):
    print(f"x{i+1} = {x[i]:.6f}")