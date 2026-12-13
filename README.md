<p align="center">
  <img src="assets/banner.svg" alt="Algorithms Lab: 16 experiments in Python" width="100%">
</p>

<p align="center">
  <img alt="Python 3.8+" src="https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white">
  <img alt="Experiments" src="https://img.shields.io/badge/Experiments-16-1f6f54">
  <img alt="Dependencies" src="https://img.shields.io/badge/Dependencies-none-lightgrey">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-yellow.svg"></a>
  <img alt="GLA University" src="https://img.shields.io/badge/GLA%20University-M.Tech%20CSE-0f2a4a">
</p>

Python implementations of the 16 experiments from the **Computability and Complexity of Algorithms Lab (MCSC 0806)**, M.Tech (CSE), Semester I, GLA University, Mathura.

Each program is a small, self-contained script. It reads its input from the keyboard and prints the result. Every file starts with a short header giving the objective and the time and space complexity. The complete lab file, with the step-by-step complexity analysis and viva questions for every experiment, is in [`docs/Algorithms_Lab_File.pdf`](docs/Algorithms_Lab_File.pdf).

## What is covered

```mermaid
pie showData title 16 experiments by topic
    "Sorting" : 7
    "Greedy" : 4
    "Dynamic programming" : 3
    "Searching" : 1
    "Graphs" : 1
```

## How the complexities compare

<p align="center">
  <img src="assets/complexity.svg" alt="Growth curves of O(1), O(log n), O(n), O(n log n), O(n^2) and O(n^3)" width="90%">
</p>

The chart is a rough picture of how fast the number of steps grows as the input gets larger. Insertion, selection and bubble sort follow the red O(n²) curve. Merge, heap and quick sort (on average) follow the orange O(n log n) curve, which is why they are preferred for large inputs.

## Experiments

### Searching and sorting

| No. | Experiment | Time complexity | Space |
|----:|------------|-----------------|-------|
| 01 | [Linear Search](experiments/exp01_linear_search.py) | Best O(1), Average O(n), Worst O(n) | O(1) |
| 02 | [Insertion Sort](experiments/exp02_insertion_sort.py) | Best O(n), Average O(n²), Worst O(n²) | O(1) |
| 03 | [Selection Sort](experiments/exp03_selection_sort.py) | O(n²) in all cases | O(1) |
| 04 | [Bubble Sort](experiments/exp04_bubble_sort.py) (with early exit) | Best O(n), Average O(n²), Worst O(n²) | O(1) |
| 05 | [Merge Sort](experiments/exp05_merge_sort.py) (bottom-up, non-recursive) | O(n log n) in all cases | O(n) |
| 06 | [Quick Sort](experiments/exp06_quick_sort.py) (non-recursive, explicit stack) | Best/Average O(n log n), Worst O(n²) | O(log n) average, O(n) worst |
| 07 | [Counting Sort](experiments/exp07_counting_sort.py) | O(n + k) in all cases | O(n + k) |
| 09 | [Heap Sort](experiments/exp09_heap_sort.py) | O(n log n) in all cases | O(1) extra |

### Greedy algorithms

| No. | Experiment | Time complexity | Space |
|----:|------------|-----------------|-------|
| 08 | [Huffman Coding](experiments/exp08_huffman_coding.py) | O(n²) with an array queue | O(n) |
| 10 | [Fractional Knapsack](experiments/exp10_fractional_knapsack.py) | Best O(n), Average/Worst O(n²) with insertion sort | O(n) |
| 11 | [Job Sequencing with Deadlines](experiments/exp11_job_sequencing.py) | Best O(n), Average/Worst O(n²) | O(n + d) |
| 14 | [Activity Selection](experiments/exp14_activity_selection.py) | O(n) for input sorted by finish time | O(n) |

### Graphs

| No. | Experiment | Time complexity | Space |
|----:|------------|-----------------|-------|
| 12 | [Depth First Search](experiments/exp12_dfs.py) (non-recursive) | O(V + E) | O(V + E) |

### Dynamic programming

| No. | Experiment | Time complexity | Space |
|----:|------------|-----------------|-------|
| 13 | [0/1 Knapsack](experiments/exp13_knapsack_01.py) | O(nm) | O(nm) |
| 15 | [Longest Common Subsequence](experiments/exp15_longest_common_subsequence.py) | O(mn) | O(mn) |
| 16 | [Matrix Chain Multiplication](experiments/exp16_matrix_chain_multiplication.py) | O(n³) | O(n²) |

> **Notes.** Merge Sort, Quick Sort, DFS and Matrix Chain are written without recursion. Quick Sort's worst case happens on already sorted input because the last element is the pivot. The Huffman program uses an array as its priority queue; a binary heap would reduce it to O(n log n).

## Sample runs

<p align="center">
  <img src="assets/terminal.svg" alt="Sample output of merge sort, longest common subsequence and matrix chain multiplication" width="90%">
</p>

## Run it

Python 3.8 or newer is enough. No third-party packages are needed.

```bash
git clone https://github.com/sundaramawasthi/Algorithms-lab.git
cd Algorithms-lab/experiments
python3 exp05_merge_sort.py
```

## Repository structure

```text
Algorithms-lab/
├── experiments/   # exp01 to exp16, one script per experiment
├── docs/          # the final lab file (PDF)
├── assets/        # images used in this README
├── LICENSE
└── README.md
```

## Author

**Sundram Awasthi**, M.Tech CSE, GLA University
[GitHub](https://github.com/sundaramawasthi) · [LinkedIn](https://www.linkedin.com/in/sundram-awasthi-97603b20b/)

## License

Released under the [MIT License](LICENSE).
