# Newton-Raphson Method
import sympy as sp

x = sp.symbols('x')
f = x**2 - 3*x + 2
df = sp.diff(f, x)
f_num = sp.lambdify(x, f, 'math')
df_num = sp.lambdify(x, df, 'math')

x0 = float(input("Enter the first guess: "))
e = 0.0001
N = int(input("Enter the maximum number of iterations: "))

# Repeat until the root is found
for i in range(N):
    derivative = df_num(x0)

    if derivative == 0:
        print("Mathematical error.")
        break

    x1 = x0 - f_num(x0) / derivative

    if abs(f_num(x1)) < e:
        print("The root is:", x1)
        break

    x0 = x1
else:
    print("Not convergent.")