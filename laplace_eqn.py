# Laplace Equation using Iterative Method
top = [1000, 2000, 1000, 1000]
bottom = [1000, 500, 0, 0]
left = [1000, 2000, 2000, 1000]
right = [1000, 500, 0, 0]

u1 = u2 = u3 = u4 = 0.0

# Update the interior values
for iteration in range(7):
    u1 = (left[1] + top[1] + u3 + u4) / 4
    u2 = (u1 + top[2] + right[1] + u4) / 4
    u3 = (left[2] + bottom[3] + right[2] + u1) / 4
    u4 = (u3 + bottom[3] + right[2] + u2) / 4

print(f"u1 = {u1:.3f}")
print(f"u2 = {u2:.3f}")
print(f"u3 = {u3:.3f}")
print(f"u4 = {u4:.3f}")