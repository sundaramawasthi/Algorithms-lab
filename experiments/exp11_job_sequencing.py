"""Experiment 11: Job Sequencing with Deadlines (greedy)

Objective : Write the algorithm for Job Scheduling (Job Sequencing with Deadlines) using the greedy method and find its complexity.
Time      : Best O(n), Average/Worst O(n^2)
Space     : O(n + d)

Run: python3 exp11_job_sequencing.py
"""

n = int(input("Enter number of jobs: "))
profit = [0] * n
deadline = [0] * n
idx = [0] * n
maxd = 0

for i in range(n):
    profit[i] = int(input("Enter profit: "))
    deadline[i] = int(input("Enter deadline: "))
    idx[i] = i
    if deadline[i] > maxd:
        maxd = deadline[i]

slot = [-1] * (maxd + 1)     # slot[1..maxd], -1 means empty

# Part A: sort job numbers by profit, highest first (insertion sort)
for j in range(1, n):                                # line 1
    key = idx[j]                                     # line 2
    i = j - 1                                        # line 3
    while i >= 0 and profit[idx[i]] < profit[key]:   # line 4
        idx[i + 1] = idx[i]                          # line 5
        i = i - 1                                    # line 6
    idx[i + 1] = key                                 # line 7

# Part B: put each job in the latest free slot on or before its deadline
total = 0                                            # line 8
for t in range(n):                                   # line 9
    j = idx[t]                                       # line 10
    s = deadline[j]                                  # line 11
    while s >= 1:                                    # line 12
        if slot[s] == -1:                            # line 13
            slot[s] = j                              # line 14
            total = total + profit[j]                # line 15
            break                                    # line 16
        s = s - 1                                    # line 17

for s in range(1, maxd + 1):
    if slot[s] != -1:
        print("Slot", s, ": job", slot[s] + 1)
    else:
        print("Slot", s, ": empty")
print("Maximum profit =", total)                     # line 18
