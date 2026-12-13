# Bisection Method
def fx(x):
    return x**2 - 4*x - 10

x0 = float(input("Enter number x0: "))
x1 = float(input("Enter number x1: "))
e = float(input("Enter tolerance level e: "))

# Check the given interval
if fx(x0) == 0:
    print("The root is:", x0)
elif fx(x1) == 0:
    print("The root is:", x1)
elif fx(x0)*fx(x1) > 0:
    print("The function has no root in the given interval.")
else:
    while True:
        x2 = (x0 + x1) / 2

        if abs(fx(x2)) < e:
            break

        if fx(x0)*fx(x2) < 0:
            x1 = x2
        else:
            x0 = x2

    print("The root is:", x2)