"""Experiment 03: Selection Sort

Objective : Write the algorithm for Selection Sort and find its complexity.
Time      : Best/Average/Worst O(n^2)
Space     : O(1)

Run: python3 exp03_selection_sort.py
"""

arr = list(map(int, input("Enter elements: ").split()))

n = len(arr)                                # line 1
for i in range(n - 1):                      # line 2
    min_idx = i                             # line 3
    for j in range(i + 1, n):               # line 4
        if arr[j] < arr[min_idx]:           # line 5
            min_idx = j                     # line 6
    temp = arr[i]                           # line 7 (swap)
    arr[i] = arr[min_idx]                   # line 7 (swap)
    arr[min_idx] = temp                     # line 7 (swap)

print("Sorted array:", arr)                 # line 8
