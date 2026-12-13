# Weddle's Rule
def f(x):
    return x**2

a = float(input("Enter the lower limit a: "))
b = float(input("Enter the upper limit b: "))
n = int(input("Enter number of intervals n: "))

# Check whether n is a multiple of 6
if n <= 0 or n % 6 != 0:
    print("Error: n must be a positive multiple of 6")
else:
    h = (b - a) / n
    total = 0

    for i in range(n + 1):
        xi = a + i*h

        if i == 0 or i == n:
            total += f(xi)
        elif i % 6 == 1 or i % 6 == 5:
            total += 5 * f(xi)
        elif i % 6 == 3:
            total += 6 * f(xi)
        elif i % 6 == 0:
            total += 2 * f(xi)
        else:
            total += f(xi)

    I = (3*h/10) * total
    print("Approximate value of integral =", I)