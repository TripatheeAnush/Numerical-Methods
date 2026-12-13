# Newton Forward Interpolation Method
def newton_forward_interpolation(x, y, value):
    n = len(x)
    diff = [[0]*n for _ in range(n)]

    # Construct forward difference table
    for i in range(n):
        diff[i][0] = y[i]

    for j in range(1, n):
        for i in range(n - j):
            diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

    h = x[1] - x[0]
    p = (value - x[0]) / h

    # Apply Newton forward formula
    y_value = diff[0][0]
    term = 1

    for i in range(1, n):
        term = term * (p - (i - 1)) / i
        y_value += term * diff[0][i]

    return y_value

x = [4, 6, 8, 10]
y = [1, 3, 8, 6]
value = 5

result = newton_forward_interpolation(x, y, value)
print("Interpolated value at x =", value, "is", result)