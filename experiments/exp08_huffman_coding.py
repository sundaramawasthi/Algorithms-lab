"""Experiment 08: Huffman Coding

Objective : Write the algorithm for Huffman Coding and find its complexity.
Time      : Best/Average/Worst O(n^2) with an array queue
Space     : O(n)

Run: python3 exp08_huffman_coding.py
"""

n = int(input("Enter number of characters: "))
ch = [""] * (2 * n - 1)
freq = [0] * (2 * n - 1)
left = [-1] * (2 * n - 1)
right = [-1] * (2 * n - 1)

for i in range(n):
    ch[i] = input("Enter character: ")
    freq[i] = int(input("Enter its frequency: "))

q = [0] * n                                       # line 8
for i in range(n):                                # line 9
    q[i] = i                                      # line 10
size = n                                          # line 11
nxt = n                                           # line 12

for i in range(n - 1):                            # line 13
    # ---- Extract-Min (lines 1 to 6): smallest node -> x ----
    pos = 0                                       # line 1
    for t in range(1, size):                      # line 2
        if freq[q[t]] < freq[q[pos]]:             # line 3
            pos = t                               # line 4
    x = q[pos]                                    # line 5
    q[pos] = q[size - 1]                          # line 6
    size = size - 1                               # line 15

    # ---- Extract-Min (lines 1 to 6): next smallest node -> y ----
    pos = 0                                       # line 1
    for t in range(1, size):                      # line 2
        if freq[q[t]] < freq[q[pos]]:             # line 3
            pos = t                               # line 4
    y = q[pos]                                    # line 5
    q[pos] = q[size - 1]                          # line 6
    size = size - 1                               # line 17

    left[nxt] = x                                 # line 18
    right[nxt] = y                                # line 19
    freq[nxt] = freq[x] + freq[y]                 # line 20
    q[size] = nxt                                 # line 21
    size = size + 1                               # line 22
    nxt = nxt + 1                                 # line 23

root = q[0]                                       # line 24

# print the codes: walk the tree with a stack (left edge = 0, right edge = 1)
print("Huffman codes:")
stack_node = [root]
stack_code = [""]
while len(stack_node) > 0:
    node = stack_node.pop()
    code = stack_code.pop()
    if left[node] == -1:
        print(ch[node], ":", code)
    else:
        stack_node.append(right[node])
        stack_code.append(code + "1")
        stack_node.append(left[node])
        stack_code.append(code + "0")

print("Total frequency at root:", freq[root])
