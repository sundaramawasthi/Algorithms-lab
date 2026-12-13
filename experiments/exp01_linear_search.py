"""Experiment 01: Linear Search

Objective : Write a program to search an element in a given array (Linear Search).
Time      : Best O(1), Average O(n), Worst O(n)
Space     : O(1)

Run: python3 exp01_linear_search.py
"""

arr = list(map(int, input("Enter elements: ").split()))
key = int(input("Enter element to search: "))

n = len(arr)                                          # line 1
for i in range(n):                                    # line 2
    if arr[i] == key:                                 # line 3
        print("Element found at position", i + 1)     # line 4
        break
else:                       # runs only when the loop ended without break
    print("Element not found")                        # line 5
