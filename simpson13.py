# Simpson's 1/3 Rule
def simpson13(x):
    return 1 / (1 + x**2)

a = float(input("Enter the lower limit a: "))
b = float(input("Enter the upper limit b: "))
n = int(input("Enter the interval n: "))

# Check whether n is even
if n <= 0 or n % 2 != 0:
    print("Invalid input interval.")
else:
    h = (b - a) / n
    total = simpson13(a) + simpson13(b)

    for i in range(1, n):
        xi = a + i*h

        if i % 2 == 0:
            total += 2*simpson13(xi)
        else:
            total += 4*simpson13(xi)

    integral = (h / 3) * total
    print("The approximate integral is:", integral)