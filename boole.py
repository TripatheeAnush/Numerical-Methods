# Boole's Rule
def boole(x):
    return x**4 + 1

a = float(input("Enter lower limit a: "))
b = float(input("Enter upper limit b: "))
n = int(input("Enter number of intervals n (multiple of 4): "))

# Check the number of intervals
if n <= 0 or n % 4 != 0:
    print("Invalid input. n must be a positive multiple of 4.")
else:
    h = (b - a) / n
    total = 7*boole(a) + 7*boole(b)

    for i in range(1, n):
        xi = a + i*h

        if i % 4 == 0:
            total += 14 * boole(xi)
        elif i % 2 == 0:
            total += 12 * boole(xi)
        else:
            total += 32 * boole(xi)

    I = (2*h/45) * total
    print("Approximate value of Integral =", I)