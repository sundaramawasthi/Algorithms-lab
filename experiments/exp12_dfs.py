"""Experiment 12: Depth First Search (non-recursive)

Objective : Write the algorithm for Depth First Search (DFS) of a graph and find its complexity.
Time      : Best/Average/Worst O(V + E)
Space     : O(V + E)

Run: python3 exp12_dfs.py
"""

# Non-recursive DFS: a stack holds the vertices that are still open (GRAY).
# colour: 0 = WHITE, 1 = GRAY, 2 = BLACK

V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))
adj = [[] for u in range(V)]

for e in range(E):
    u = int(input("Edge from: "))
    v = int(input("Edge to: "))
    adj[u].append(v)

color = [0] * V                                  # line 1
parent = [-1] * V                                # line 1
d = [0] * V                                      # line 1
f = [0] * V                                      # line 1
nextv = [0] * V      # position of the next neighbour to check   # line 1
time = 0                                         # line 2

for s in range(V):                               # line 3
    if color[s] == 0:                            # line 4
        stack = [s]                              # line 5  (start a new tree)
        time = time + 1                          # line 5
        color[s] = 1                             # line 5
        d[s] = time                              # line 5
        while len(stack) > 0:                    # line 6
            u = stack[len(stack) - 1]            # line 7  (top of the stack)
            if nextv[u] < len(adj[u]):           # line 8
                v = adj[u][nextv[u]]             # line 9
                nextv[u] = nextv[u] + 1          # line 9
                if color[v] == 0:                # line 10
                    parent[v] = u                # line 11
                    time = time + 1              # line 11
                    color[v] = 1                 # line 11
                    d[v] = time                  # line 11
                    stack.append(v)              # line 11
            else:
                color[u] = 2                     # line 12
                time = time + 1                  # line 12
                f[u] = time                      # line 12
                stack.pop()                      # line 12

for u in range(V):
    print("Vertex", u, ": d =", d[u], " f =", f[u], " parent =", parent[u])
