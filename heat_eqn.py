# Heat Equation using Finite Difference Method

import math

h = 0.2
n = int(1/h) + 1
k = 0.02
t_final = 0.1
time_steps = int(t_final / k)

x = [i*h for i in range(n)]
u = [math.sin(math.pi*xi) for xi in x]
u[0] = u[-1] = 0

# Apply the finite difference formula
for j in range(time_steps):
    u_new = u.copy()
    for i in range(1, n-1):
        u_new[i] = 0.5 * (u[i-1] + u[i+1])
    u_new[0] = 0
    u_new[-1] = 0
    u = u_new
    print(f"t = {(j+1)*k:.2f}: {[round(val, 4) for val in u]}")