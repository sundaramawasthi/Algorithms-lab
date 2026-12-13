"""Experiment 05: Merge Sort (bottom-up, non-recursive)

Objective : Write the algorithm for Merge Sort and find its complexity.
Time      : Best/Average/Worst O(n log n)
Space     : O(n)

Run: python3 exp05_merge_sort.py
"""

# Bottom-up (non-recursive) merge sort:
# merge blocks of size 1, then 2, then 4, ... until one sorted block is left.
arr = list(map(int, input("Enter elements: ").split()))
n = len(arr)

size = 1                                          # line 11
while size < n:                                   # line 12
    low = 0                                       # line 13
    while low < n:                                # line 14
        mid = low + size - 1                      # line 15
        high = low + 2 * size - 1                 # line 15
        if mid > n - 1:                           # line 16
            mid = n - 1
        if high > n - 1:                          # line 16
            high = n - 1

        # ---- merge arr[low..mid] and arr[mid+1..high] (lines 1 to 10) ----
        L = arr[low:mid + 1]                      # line 1
        R = arr[mid + 1:high + 1]                 # line 2
        i = 0                                     # line 3
        j = 0                                     # line 3
        k = low                                   # line 4
        while i < len(L) and j < len(R):          # line 5
            if L[i] <= R[j]:                      # line 6
                arr[k] = L[i]                     # line 7
                i = i + 1                         # line 7
            else:
                arr[k] = R[j]                     # line 7
                j = j + 1                         # line 7
            k = k + 1                             # line 8
        while i < len(L):                         # line 9
            arr[k] = L[i]                         # line 10
            i = i + 1                             # line 10
            k = k + 1                             # line 10
        while j < len(R):                         # line 9
            arr[k] = R[j]                         # line 10
            j = j + 1                             # line 10
            k = k + 1                             # line 10
        # ------------------------------------------------------------------

        low = low + 2 * size                      # line 17
    size = size * 2                               # line 18

print("Sorted array merge sort:", arr)
