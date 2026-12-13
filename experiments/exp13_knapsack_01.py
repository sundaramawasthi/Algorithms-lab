"""Experiment 13: 0/1 Knapsack (dynamic programming)

Objective : Write the algorithm for the 0/1 Knapsack Problem using Dynamic Programming and find its complexity.
Time      : Best/Average/Worst O(nm)
Space     : O(nm)

Run: python3 exp13_knapsack_01.py
"""

n = int(input("Enter number of items: "))
m = int(input("Enter knapsack capacity: "))
p = [0] * (n + 1)
wt = [0] * (n + 1)
for i in range(1, n + 1):
    p[i] = int(input("Enter profit: "))
    wt[i] = int(input("Enter weight: "))

K = [[0] * (m + 1) for i in range(n + 1)]       # line 1
for i in range(1, n + 1):                       # line 2
    for w in range(0, m + 1):                   # line 3
        if wt[i] <= w:                          # line 4
            a = p[i] + K[i - 1][w - wt[i]]      # line 5
            b = K[i - 1][w]                     # line 6
            if a > b:                           # line 7
                K[i][w] = a                     # line 8
            else:
                K[i][w] = b                     # line 9
        else:
            K[i][w] = K[i - 1][w]               # line 10

print("DP table:")
for i in range(n + 1):
    for w in range(m + 1):
        print(K[i][w], end=" ")
    print()
print("Maximum profit =", K[n][m])              # line 11

w = m
print("Items selected:", end=" ")
for i in range(n, 0, -1):
    if K[i][w] != K[i - 1][w]:
        print(i, end=" ")
        w = w - wt[i]
print()
