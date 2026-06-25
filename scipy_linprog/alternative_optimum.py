from scipy.optimize import linprog

# Objective: maximize 3*x1 + 4*x2 + 3*x3
c = [-3, -4, -3]

# Constraints
A = [[1, 2, 1],
     [1, 8, 4],
     [3, 6, 3]]
b = [960, 5000, 2400]

# Solve first LP to get maximum value
result = linprog(c, A_ub=A, b_ub=b, method="highs")
Z_max = -result.fun
print("One optimal solution:", result.x, "Z_max:", Z_max)

# Now find another solution along the same optimal face
# Add equality constraint: 3*x1 + 4*x2 + 3*x3 = Z_max
A_eq = [[3, 4, 3]]
b_eq = [Z_max]

# Maximize x2 along the optimal face
c2 = [0, -1, 0]  # length must be 3!
result2 = linprog(c2, A_ub=A, b_ub=b, A_eq=A_eq, b_eq=b_eq, method="highs")

print("Another optimal solution:", result2.x)
