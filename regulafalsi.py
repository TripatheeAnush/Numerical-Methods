# Regula Falsi (False Position) Method

def fx(x):
    return x**2 - x - 2

x0 = float(input("Enter number x0: "))
x1 = float(input("Enter number x1: "))
e = float(input("Enter tolerance level e: "))

# Check the initial interval
if fx(x0) == 0:
    print("The root is:", x0)
elif fx(x1) == 0:
    print("The root is:", x1)
elif fx(x0)*fx(x1) > 0:
    print("The function has no root in the given interval.")
else:
    for i in range(1000):
        deno = fx(x1) - fx(x0)

        if deno == 0:
            print("Mathematical error.")
            break

        x2 = (x0*fx(x1) - x1*fx(x0)) / deno

        if abs(fx(x2)) < e:
            print("The root is:", x2)
            break

        if fx(x0)*fx(x2) < 0:
            x1 = x2
        else:
            x0 = x2
    else:
        print("Not convergent.")