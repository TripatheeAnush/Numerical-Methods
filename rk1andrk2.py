# Runge-Kutta First and Second Order Methods
def f(x, y):
    return x + y**2
x = float(input("Enter initial value of x: "))
y = float(input("Enter initial value of y: "))
xn = float(input("Enter final value xn: "))
h = float(input("Enter step size h: "))
n = int((xn - x) / h)

y1 = y
y2 = y

print("\nx\t\tRK1\t\tRK2")
print(f"{x:.1f}\t\t{y1:.5f}\t\t{y2:.5f}")

# Apply RK1 and RK2 methods
for i in range(n):

    # RK1 (Euler Method)
    k1 = h * f(x, y1)
    y1 = y1 + k1

    # RK2 (Midpoint Method)
    k1 = h * f(x, y2)
    k2 = h * f(x + h/2, y2 + k1/2)
    y2 = y2 + k2

    x = x + h

    print(f"{x:.1f}\t\t{y1:.5f}\t\t{y2:.5f}")

print("\nFinal Values:")
print("RK1 =", round(y1, 5))
print("RK2 =", round(y2, 5))
