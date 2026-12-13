# Finite Difference Method for Boundary Value Problems
import numpy as np

def p_func(x): return x
def q_func(x): return 1
def r_func(x): return 3*x*x + 2

a = float(input("Enter a: "))
b = float(input("Enter b: "))
ya = float(input("Enter y(a): "))
yb = float(input("Enter y(b): "))
h = float(input("Enter step size: "))

n = int(round((b - a) / h))
m = n - 1

# Form the coefficient matrix
A = np.zeros((m, m))
B = np.zeros(m)

for i in range(m):
    x = a + (i + 1)*h
    p, q, r = p_func(x), q_func(x), r_func(x)

    left = 1 - (h*p)/2
    middle = -2 + h*h*q
    right = 1 + (h*p)/2

    A[i][i] = middle

    if i != 0:
        A[i][i-1] = left

    if i != m-1:
        A[i][i+1] = right

    B[i] = h*h*r

# Include boundary values
B[0] -= (1 - (h*p_func(a+h))/2) * ya
B[m-1] -= (1 + (h*p_func(b-h))/2) * yb

Y = np.linalg.solve(A, B)

print("\nSolution")
print("x\ty")
print(a, "\t", ya)

for i in range(m):
    print(round(a + (i+1)*h, 2), "\t", round(Y[i], 5))

print(b, "\t", yb)