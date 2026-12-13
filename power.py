# Power Method for Finding Dominant Eigenvalue and Eigenvector
import numpy as np

A = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
X = np.array([1.0, 0.0, 0.0])
e = 0.0001
k_old = 0

# Repeat until the eigenvalue converges
while True:
    y = np.dot(A, X)
    k = max(abs(y))
    X = y / k

    if abs(k - k_old) < e:
        break

    k_old = k

print("Dominant Eigen value:", k)
print("Dominant Eigen vector:", X)