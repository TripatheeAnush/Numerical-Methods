# Lagrange Interpolation Method
def lagrange_interpolation(x_points, y_points, x):
    n = len(x_points)
    result = 0

    # Calculate Lagrange basis terms
    for i in range(n):
        term = 1

        for j in range(n):
            if j != i:
                term *= (x - x_points[j]) / (x_points[i] - x_points[j])

        result += y_points[i] * term

    return result

x_points = [0, 1, 2, 5]
y_points = [2, 3, 12, 147]
x = 3

y = lagrange_interpolation(x_points, y_points, x)
print(f"Interpolated value at x = {x} is {y}")