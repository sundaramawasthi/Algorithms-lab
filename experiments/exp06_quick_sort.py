"""Experiment 06: Quick Sort (non-recursive, explicit stack)

Objective : Write the algorithm for Quick Sort and find its complexity.
Time      : Best/Average O(n log n), Worst O(n^2)
Space     : O(log n) best/average, O(n) worst

Run: python3 exp06_quick_sort.py
"""

# Non-recursive quick sort: a stack keeps the parts still to be sorted.
arr = list(map(int, input("Enter elements: ").split()))
n = len(arr)

stack = [[0, n - 1]]
while len(stack) > 0:
    pair = stack.pop()
    low = pair[0]
    high = pair[1]
    if low < high:                                    # line 9
        # ---- partition (lines 1 to 8): last element is the pivot ----
        pivot = arr[high]                             # line 1
        i = low - 1                                   # line 2
        for j in range(low, high):                    # line 3
            if arr[j] <= pivot:                       # line 4
                i = i + 1                             # line 5
                temp = arr[i]                         # line 6 (swap)
                arr[i] = arr[j]                       # line 6 (swap)
                arr[j] = temp                         # line 6 (swap)
        temp = arr[i + 1]                             # line 7 (swap)
        arr[i + 1] = arr[high]                        # line 7 (swap)
        arr[high] = temp                              # line 7 (swap)
        p = i + 1                                     # line 8
        # -------------------------------------------------------------
        stack.append([low, p - 1])                    # line 11 (left part)
        stack.append([p + 1, high])                   # line 12 (right part)

print("Sorted array quick sort:", arr)
