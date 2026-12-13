# Simpson's 3/8 Rule
def simpson38(x):
    return 1 / (1 + x**2)

a = float(input("Enter lower limit a: "))
b = float(input("Enter upper limit b: "))
n = int(input("Enter the intervals n: "))

# Check whether n is divisible by 3
if n <= 0 or n % 3 != 0:
    print("Invalid input interval.")
else:
    h = (b - a) / n
    total = simpson38(a) + simpson38(b)

    for i in range(1, n):
        xi = a + i*h

        if i % 3 == 0:
            total += 2*simpson38(xi)
        else:
            total += 3*simpson38(xi)

    integral = (3/8) * h * total
    print("The approximate integral is:", integral)