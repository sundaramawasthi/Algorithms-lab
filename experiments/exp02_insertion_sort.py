"""Experiment 02: Insertion Sort

Objective : Write the algorithm for Insertion Sort and find its complexity.
Time      : Best O(n), Average O(n^2), Worst O(n^2)
Space     : O(1)

Run: python3 exp02_insertion_sort.py
"""

arr = list(map(int, input("Enter elements: ").split()))
n = len(arr)

for j in range(1, n):                       # line 1
    key = arr[j]                            # line 2
    i = j - 1                               # line 3
    while i >= 0 and arr[i] > key:          # line 4
        arr[i + 1] = arr[i]                 # line 5
        i = i - 1                           # line 6
    arr[i + 1] = key                        # line 7

print("Sorted array:", arr)
