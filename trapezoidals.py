# Trapezoidal Rule
def trapezoidal(x):
    return 1 / (1 + x**2)

a = float(input("Enter the lower limit a: "))
b = float(input("Enter the upper limit b: "))
n = int(input("Enter the intervals n: "))

if n <= 0:
    print("Invalid number of intervals.")
else:
    h = (b - a) / n
    total = trapezoidal(a) + trapezoidal(b)

    # Add the values at interior points
    for i in range(1, n):
        xi = a + i*h
        total += 2 * trapezoidal(xi)

    integral = (h / 2) * total
    print("The approximate integral is:", integral)