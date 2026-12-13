# Algorithms Lab

Python implementations of the 16 experiments from the **Computability and Complexity of Algorithms Lab (MCSC 0806)**, M.Tech (CSE), Semester I, GLA University, Mathura.

Each program is a small, self-contained script that reads its input from the keyboard and prints the result. Every file starts with a short header giving the objective and the time and space complexity. The complete lab file, with the step-by-step complexity analysis, sample output and viva questions for each experiment, is in [`docs/Algorithms_Lab_File.pdf`](docs/Algorithms_Lab_File.pdf).

## Experiments

| No. | Experiment | Time complexity | Space |
|----:|------------|-----------------|-------|
| 01 | [Linear Search](experiments/exp01_linear_search.py) | Best O(1), Average O(n), Worst O(n) | O(1) |
| 02 | [Insertion Sort](experiments/exp02_insertion_sort.py) | Best O(n), Average O(n²), Worst O(n²) | O(1) |
| 03 | [Selection Sort](experiments/exp03_selection_sort.py) | Best/Average/Worst O(n²) | O(1) |
| 04 | [Bubble Sort (with early exit)](experiments/exp04_bubble_sort.py) | Best O(n), Average O(n²), Worst O(n²) | O(1) |
| 05 | [Merge Sort (bottom-up, non-recursive)](experiments/exp05_merge_sort.py) | Best/Average/Worst O(n log n) | O(n) |
| 06 | [Quick Sort (non-recursive, explicit stack)](experiments/exp06_quick_sort.py) | Best/Average O(n log n), Worst O(n²) | O(log n) best/average, O(n) worst |
| 07 | [Counting Sort (linear-time sort)](experiments/exp07_counting_sort.py) | Best/Average/Worst O(n + k) | O(n + k) |
| 08 | [Huffman Coding](experiments/exp08_huffman_coding.py) | Best/Average/Worst O(n²) with an array queue | O(n) |
| 09 | [Heap Sort](experiments/exp09_heap_sort.py) | Best/Average/Worst O(n log n) | O(1) extra |
| 10 | [Fractional Knapsack (greedy)](experiments/exp10_fractional_knapsack.py) | Best O(n), Average/Worst O(n²) with insertion sort | O(n) |
| 11 | [Job Sequencing with Deadlines (greedy)](experiments/exp11_job_sequencing.py) | Best O(n), Average/Worst O(n²) | O(n + d) |
| 12 | [Depth First Search (non-recursive)](experiments/exp12_dfs.py) | Best/Average/Worst O(V + E) | O(V + E) |
| 13 | [0/1 Knapsack (dynamic programming)](experiments/exp13_knapsack_01.py) | Best/Average/Worst O(nm) | O(nm) |
| 14 | [Activity Selection (greedy)](experiments/exp14_activity_selection.py) | Best/Average/Worst O(n) for input sorted by finish time | O(n) |
| 15 | [Longest Common Subsequence (dynamic programming)](experiments/exp15_longest_common_subsequence.py) | Best/Average/Worst O(mn) | O(mn) |
| 16 | [Matrix Chain Multiplication (dynamic programming)](experiments/exp16_matrix_chain_multiplication.py) | Best/Average/Worst O(n³) | O(n²) |

Complexity notes: Merge Sort, Quick Sort, DFS and the Matrix Chain program are written without recursion. Quick Sort's worst case happens on already sorted input because the last element is the pivot. The Huffman program uses an array as its priority queue; a binary heap would reduce it to O(n log n).

## Requirements

Python 3.8 or newer. No third-party packages are needed.

## Run

```bash
git clone https://github.com/sundaramawasthi/Algorithms-lab.git
cd Algorithms-lab/experiments
python3 exp05_merge_sort.py
```

Example:

```text
$ python3 exp05_merge_sort.py
Enter elements: 5 3 9 1 3 0
Sorted array merge sort: [0, 1, 3, 3, 5, 9]
```

## Repository structure

```text
Algorithms-lab/
├── experiments/   # exp01 to exp16, one script per experiment
├── docs/          # the final lab file (PDF)
├── LICENSE
└── README.md
```

## Author

Sundram Awasthi, M.Tech CSE, GLA University.
[GitHub](https://github.com/sundaramawasthi) · [LinkedIn](https://www.linkedin.com/in/sundram-awasthi-97603b20b/)

## License

Released under the [MIT License](LICENSE).
