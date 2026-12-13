"""Experiment 15: Longest Common Subsequence (dynamic programming)

Objective : Write the algorithm for the Longest Common Subsequence (LCS) using Dynamic Programming and find its complexity.
Time      : Best/Average/Worst O(mn)
Space     : O(mn)

Run: python3 exp15_longest_common_subsequence.py
"""

# b[i][j]: 1 = diagonal, 2 = up, 3 = left
X = input("Enter first string X: ")
Y = input("Enter second string Y: ")
m = len(X)
n = len(Y)

c = [[0] * (n + 1) for i in range(m + 1)]       # line 1
b = [[0] * (n + 1) for i in range(m + 1)]       # line 2
for i in range(1, m + 1):                       # line 3
    for j in range(1, n + 1):                   # line 4
        if X[i - 1] == Y[j - 1]:                # line 5
            c[i][j] = c[i - 1][j - 1] + 1       # line 6
            b[i][j] = 1                         # line 7
        elif c[i - 1][j] >= c[i][j - 1]:        # line 8
            c[i][j] = c[i - 1][j]               # line 9
            b[i][j] = 2                         # line 10
        else:
            c[i][j] = c[i][j - 1]               # line 11
            b[i][j] = 3                         # line 12

print("Table c:")
for i in range(m + 1):
    for j in range(n + 1):
        print(c[i][j], end=" ")
    print()
print("Length of LCS =", c[m][n])               # line 13

# trace back from c[m][n] to build the LCS (collected backwards)
lcs = ""
i = m
j = n
while i > 0 and j > 0:
    if b[i][j] == 1:
        lcs = X[i - 1] + lcs
        i = i - 1
        j = j - 1
    elif b[i][j] == 2:
        i = i - 1
    else:
        j = j - 1
print("LCS =", lcs)
