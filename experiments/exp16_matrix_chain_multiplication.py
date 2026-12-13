"""Experiment 16: Matrix Chain Multiplication (dynamic programming)

Objective : Write the algorithm for Matrix Chain Multiplication using Dynamic Programming and find its complexity.
Time      : Best/Average/Worst O(n^3)
Space     : O(n^2)

Run: python3 exp16_matrix_chain_multiplication.py
"""

n = int(input("Enter number of matrices: "))
p = [0] * (n + 1)
print("Enter dimensions p0, p1, ..., pn (matrix Ai is p(i-1) x p(i))")
for i in range(n + 1):
    p[i] = int(input("Enter dimension: "))

INF = 999999999                                               # line 1
m = [[0] * (n + 1) for i in range(n + 1)]                     # line 2
s = [[0] * (n + 1) for i in range(n + 1)]                     # line 3
for L in range(2, n + 1):                                     # line 4
    for i in range(1, n - L + 2):                             # line 5
        j = i + L - 1                                         # line 6
        m[i][j] = INF                                         # line 7
        for k in range(i, j):                                 # line 8
            q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]    # line 9
            if q < m[i][j]:                                   # line 10
                m[i][j] = q                                   # line 11
                s[i][j] = k                                   # line 12

print("Table m:")
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if j >= i:
            print(m[i][j], end="  ")
        else:
            print("-", end="  ")
    print()
print("Minimum number of multiplications =", m[1][n])         # line 13

# build the bracketing with a stack (no recursion).
# Stack items: a text piece such as "(" or ")", or a range [i, j].
result = ""
stack = [[1, n]]
while len(stack) > 0:
    item = stack.pop()
    if type(item) == str:
        result = result + item
    elif item[0] == item[1]:
        result = result + "A" + str(item[0])
    else:
        k = s[item[0]][item[1]]
        stack.append(")")
        stack.append([k + 1, item[1]])
        stack.append([item[0], k])
        stack.append("(")
print("Optimal parenthesization:", result)
