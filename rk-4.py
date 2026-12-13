# Fourth Order Runge-Kutta Method
def f(x, y):
    return x + y**2

x = float(input("Enter initial value of x: "))
y = float(input("Enter initial value of y: "))
xn = float(input("Enter final value xn: "))
h = float(input("Enter step size h: "))

n = int((xn - x) / h)

print("x\t\ty")
print(x, "\t", round(y, 5))

# Calculate next value using four slopes
for i in range(n):
    k1 = h * f(x, y)
    k2 = h * f(x + h/2, y + k1/2)
    k3 = h * f(x + h/2, y + k2/2)
    k4 = h * f(x + h, y + k3)

    y = y + (k1 + 2*k2 + 2*k3 + k4) / 6
    x = x + h

    print(round(x, 1), "\t", round(y, 5))

print(f"\nValue of y({x:.2f}) =", round(y, 5))