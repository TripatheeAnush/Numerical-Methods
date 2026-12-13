# Poisson Equation using Finite Difference Method
def f(x, y):
    return -10 + (x**2 + y**2 + 10)

h = 1
u = [[0]*4 for _ in range(4)]

# Apply finite difference formula
for iteration in range(25):
    for i in range(1, 3):
        for j in range(1, 3):
            u[i][j] = (1/4) * (
                u[i-1][j] + u[i+1][j] +
                u[i][j-1] + u[i][j+1] -
                (h**2)*f(i*h, j*h)
            )

u1, u2, u3, u4 = u[1][2], u[2][2], u[1][1], u[2][1]

print(f"u1 = {u1:.2f}")
print(f"u2 = {u2:.2f}")
print(f"u3 = {u3:.2f}")
print(f"u4 = {u4:.2f}")