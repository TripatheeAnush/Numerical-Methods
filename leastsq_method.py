# Least Squares Method for a Straight Line
def least_square_method(x, y):
    n = len(x)
    sum_x = sum_y = sum_xy = sum_x2 = 0

    # Calculate required summations
    for i in range(n):
        sum_x += x[i]
        sum_y += y[i]
        sum_xy += x[i]*y[i]
        sum_x2 += x[i]*x[i]

    denominator = n*sum_x2 - sum_x**2

    if denominator == 0:
        print("Cannot calculate a best fit line.")
        return

    b = (n*sum_xy - sum_x*sum_y) / denominator
    a = (sum_y - b*sum_x) / n

    print("Best fit line:")
    print("y =", round(a, 2), "+", round(b, 2), "x")

x = [0, 2, 5, 7]
y = [-1, 3, 7, 10]

least_square_method(x, y)