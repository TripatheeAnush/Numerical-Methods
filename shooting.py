# Shooting Method using Euler's Method
def f1(x, y, z):
    return z
def f2(x, y, z):
    return x - y + z
def euler(x0, y0, z0, h, xn):
    x, y, z = x0, y0, z0
    n = int((xn - x0) / h)

    # Solve using Euler's method
    for i in range(n):
        y = y + h * f1(x, y, z)
        z = z + h * f2(x, y, z)
        x = x + h

    return y
x0 = float(input("Enter x0: "))
y0 = float(input("Enter y(x0): "))
xn = float(input("Enter xn: "))
yn = float(input("Enter y(xn): "))
h = float(input("Enter step size: "))
g1 = float(input("Enter first guess of y'(x0): "))
g2 = float(input("Enter second guess of y'(x0): "))

y1 = euler(x0, y0, g1, h, xn)
y2 = euler(x0, y0, g2, h, xn)

if y2 == y1:
    print("Cannot calculate the corrected initial slope.")
    raise SystemExit

# Estimate the correct initial slope
g = g1 + (yn - y1) * (g2 - g1) / (y2 - y1)
print("\nCorrected initial slope =", g)

x, y, z = x0, y0, g
n = int((xn - x0) / h)

print("\nx\ty\tdy/dx")

for i in range(n + 1):
    print(f"{x:.2f}\t{y:.6f}\t{z:.6f}")

    if i < n:
        y = y + h * f1(x, y, z)
        z = z + h * f2(x, y, z)
        x = x + h