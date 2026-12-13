"""Experiment 07: Counting Sort (linear-time sort)

Objective : Write the algorithm for Linear Sort (Counting Sort) and find its complexity.
Time      : Best/Average/Worst O(n + k)
Space     : O(n + k)

Run: python3 exp07_counting_sort.py
"""

arr = list(map(int, input("Enter non-negative integers: ").split()))

n = len(arr)                                    # line 1
if n == 0:                                      # line 2
    exit()
k = max(arr)                                    # line 3
count = [0] * (k + 1)                           # line 4
for x in arr:                                   # line 5
    count[x] += 1                               # line 6
for i in range(1, k + 1):                       # line 7
    count[i] += count[i - 1]                    # line 8
output = [0] * n                                # line 9
for j in range(n - 1, -1, -1):                  # line 10
    count[arr[j]] -= 1                          # line 11
    output[count[arr[j]]] = arr[j]              # line 12

print("Sorted array counting sort:", output)                  # line 13
