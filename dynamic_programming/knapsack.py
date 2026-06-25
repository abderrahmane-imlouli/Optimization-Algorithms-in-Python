items = int(input("Enter the number of items: "))

Pi = []
Wi = []

for i in range(items):
    P = int(input(f"Enter Profit P{i+1}: "))
    W = int(input(f"Enter Weight W{i+1}: "))
    Pi.append(P)
    Wi.append(W)

J = int(input("Enter the knapsack capacity: "))

# DP table
dp = [[0 for _ in range(J + 1)] for _ in range(items + 1)]

# Fill DP table
for i in range(1, items + 1):
    for j in range(1, J + 1):
        if Wi[i-1] > j:
            dp[i][j] = dp[i-1][j]
        else:
            dp[i][j] = max(dp[i-1][j],
                           Pi[i-1] + dp[i-1][j - Wi[i-1]])

# Print DP table
print("\n DP Table:")
for row in dp:
    print(row)

print("\n Maximum profit:", dp[items][J])

# Backtracking to find selected items
selected_items = []

i = items
j = J

while i > 0 and j > 0:
    if dp[i][j] != dp[i-1][j]:
        selected_items.append(i)   # item number
        j -= Wi[i-1]
    i -= 1

selected_items.reverse()

print("\nSelected items:")
for item in selected_items:
    print(f"Item {item} (P={Pi[item-1]}, W={Wi[item-1]})")
