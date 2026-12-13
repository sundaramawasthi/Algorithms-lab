"""Experiment 14: Activity Selection (greedy)

Objective : Write the algorithm for the Activity Selection Problem using the greedy method and find its complexity.
Time      : Best/Average/Worst O(n) for input sorted by finish time
Space     : O(n)

Run: python3 exp14_activity_selection.py
"""

n = int(input("Enter number of activities: "))
s = [0] * (n + 1)
f = [0] * (n + 1)
A = [0] * (n + 1)
print("Enter activities in increasing order of finish time")
for i in range(1, n + 1):
    s[i] = int(input("Enter start time: "))
    f[i] = int(input("Enter finish time: "))

A[1] = 1                          # line 1
count = 1                         # line 2
k = 1                             # line 3
for m in range(2, n + 1):         # line 4
    if s[m] >= f[k]:              # line 5
        count = count + 1         # line 6
        A[count] = m              # line 7
        k = m                     # line 8

print("Number of activities selected =", count)     # line 9
print("Selected activities:")
for i in range(1, count + 1):
    print("a", A[i], ": start =", s[A[i]], " finish =", f[A[i]])
