"""Experiment 10: Fractional Knapsack (greedy)

Objective : Write the algorithm for the Greedy Approach (Fractional Knapsack Problem) and find its complexity.
Time      : Best O(n), Average/Worst O(n^2) with insertion sort
Space     : O(n)

Run: python3 exp10_fractional_knapsack.py
"""

n = int(input("Enter number of items: "))
p = [0] * n
w = [0] * n
r = [0] * n
x = [0] * n
idx = [0] * n

for i in range(n):
    p[i] = int(input("Enter profit: "))
    w[i] = int(input("Enter weight: "))
    r[i] = p[i] / w[i]
    idx[i] = i
M = int(input("Enter knapsack capacity: "))

# Part A: sort items by profit/weight ratio, highest first (insertion sort)
for j in range(1, n):                        # line 1
    key = idx[j]                             # line 2
    i = j - 1                                # line 3
    while i >= 0 and r[idx[i]] < r[key]:     # line 4
        idx[i + 1] = idx[i]                  # line 5
        i = i - 1                            # line 6
    idx[i + 1] = key                         # line 7

# Part B: greedy loop - take items in that order
U = M                                        # line 8
profit = 0                                   # line 9
for t in range(n):                           # line 10
    i = idx[t]                               # line 11
    if w[i] <= U:                            # line 12
        x[i] = 1                             # line 13
        U = U - w[i]                         # line 14
        profit = profit + p[i]               # line 15
    else:
        x[i] = U / w[i]                      # line 16
        profit = profit + x[i] * p[i]        # line 17
        break                                # line 18

print("Item Profit Weight Ratio Fraction-taken")
for i in range(n):
    print(i + 1, p[i], w[i], r[i], x[i])
print("Maximum profit =", profit)            # line 19
