# from scipy.optimize import linprog
# # Coefficients of the objective function
# c = [-3, -2] # Negative because linprog minimizes by default
# # Coefficients of the constraints
# A = [[1, 2], [3, 2]]
# b = [4, 6]
# # Solve the problem using the simplex method
# result = linprog(c, A_ub=A, b_ub=b, method="simplex")
# print("Solution:", result.x) # Solution of variables x1, x2
# print("Optimal value:", result.fun) # Optimal value of the

from scipy.optimize import linprog

# Objective function coefficients (maximize 3*x1 + 2*x2)
c = [-3,-4, -3]  # negate for maximization

# Constraints (Ax <= b)
A = [[1,0,1],
     [1,8, 4],
     [3,6,3]]
b = [960, 5000,2400]

# Solve the LP
result = linprog(c, A_ub=A, b_ub=b, method="highs")

if result.success:
    print("Optimal solution:", result.x)
    print("Maximum value:", -result.fun)  # negate to get original maximized value
else:
    print("Optimization failed:", result.message)
