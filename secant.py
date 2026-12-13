def f(x):
    return x**2 - 4

def secant(x0, x1, tol=1e-6, max_iter=50):
    for i in range(max_iter):
        f0, f1 = f(x0), f(x1)

        # Avoid division by zero in the formula
        if f1 == f0:
            print("Division by zero")
            return None

        # Secant formula
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        print(f"Iter {i+1}: x = {x2:.6f}")

        # Stop when two successive values are close enough
        if abs(x2 - x1) < tol:
            return x2

        # Shift values for the next iteration
        x0, x1 = x1, x2

    return x2

# Two initial guesses
root = secant(1, 3)
print("Root:", root)