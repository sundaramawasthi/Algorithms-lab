"""Experiment 04: Bubble Sort (with early exit)

Objective : Write the algorithm for Bubble Sort and find its complexity.
Time      : Best O(n), Average O(n^2), Worst O(n^2)
Space     : O(1)

Run: python3 exp04_bubble_sort.py
"""

arr = list(map(int, input("Enter elements: ").split()))

n = len(arr)                                # line 1
for i in range(n - 1):                      # line 2
    swapped = False                         # line 3
    for j in range(n - 1 - i):              # line 4
        if arr[j] > arr[j + 1]:             # line 5
            temp = arr[j]                   # line 6 (swap)
            arr[j] = arr[j + 1]             # line 6 (swap)
            arr[j + 1] = temp               # line 6 (swap)
            swapped = True                  # line 7
    if not swapped:                         # line 8
        break                               # line 9

print("Sorted array bubble sort:", arr)                 # line 10
