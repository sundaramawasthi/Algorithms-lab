"""Experiment 09: Heap Sort

Objective : Write the algorithm for Heap Sort and find its complexity.
Time      : Best/Average/Worst O(n log n)
Space     : O(1) extra

Run: python3 exp09_heap_sort.py
"""

n = int(input("Enter number of elements: "))
A = [0] * (n + 1)          # index 0 is not used
for i in range(1, n + 1):
    A[i] = int(input("Enter element: "))

heap_size = n                                         # line 13

# Build the max heap: sift down every node from n // 2 up to 1
for start in range(n // 2, 0, -1):                    # line 14
    i = start                                         # line 15
    while True:                                   # line 15, Max-Heapify
        l = 2 * i                                     # line 1
        r = 2 * i + 1                                 # line 2
        largest = i                                   # line 3
        if l <= heap_size and A[l] > A[largest]:      # line 4
            largest = l                               # line 5
        if r <= heap_size and A[r] > A[largest]:      # line 6
            largest = r                               # line 7
        if largest == i:                              # line 8
            break
        temp = A[i]                                   # line 9
        A[i] = A[largest]                             # line 10
        A[largest] = temp                             # line 11
        i = largest                                   # line 12

# Sort: move the maximum to the end, shrink the heap, sift down the new root
for last in range(n, 1, -1):                          # line 16
    temp = A[1]                                       # line 17
    A[1] = A[last]                                    # line 18
    A[last] = temp                                    # line 19
    heap_size = heap_size - 1                         # line 20

    i = 1                                             # line 21
    while True:                                   # line 21, Max-Heapify
        l = 2 * i                                     # line 1
        r = 2 * i + 1                                 # line 2
        largest = i                                   # line 3
        if l <= heap_size and A[l] > A[largest]:      # line 4
            largest = l                               # line 5
        if r <= heap_size and A[r] > A[largest]:      # line 6
            largest = r                               # line 7
        if largest == i:                              # line 8
            break
        temp = A[i]                                   # line 9
        A[i] = A[largest]                             # line 10
        A[largest] = temp                             # line 11
        i = largest                                   # line 12

print("Sorted heap array:", end=" ")
for i in range(1, n + 1):
    print(A[i], end=" ")
print()
