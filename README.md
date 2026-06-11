# Assignment 4: Heap Data Structures Implementation, Analysis, and Applications

This repository contains a complete Python implementation of:

1. Heapsort using an array-based max-heap
2. A binary max-heap priority queue
3. A non-preemptive highest-priority-first scheduler simulation
4. An empirical benchmark comparing Heapsort, Quicksort, and Merge Sort

## Repository Contents

| File | Purpose |
|---|---|
| `heapsort.py` | Max-heap construction, heapify, and Heapsort implementation |
| `priority_queue.py` | `Task` class, max-heap priority queue, and scheduler simulation |
| `benchmark.py` | Empirical timing comparison of Heapsort, Quicksort, and Merge Sort |
| `tests.py` | Basic correctness tests for sorting, priority queue operations, and scheduler behavior |
| `report.md` | Written report with design choices, complexity analysis, benchmark discussion, and scheduler analysis |
| `report.docx` | Formatted Microsoft Word version of the report |
| `sample_scheduler_output.txt` | Example scheduler output |
| `sample_benchmark_output.txt` | Example benchmark output |

## Requirements

Python 3.10 or newer is recommended. No third-party packages are required for the source code.

## How to Run

Run the Heapsort demo:

```bash
python heapsort.py
```

Run the priority queue scheduler demo:

```bash
python priority_queue.py
```

Run the empirical benchmark:

```bash
python benchmark.py
```

Run the tests:

```bash
python tests.py
```

## Summary of Findings

Heapsort has `O(n log n)` time complexity in the best, average, and worst cases because after building the heap, it performs `n - 1` extract-and-heapify operations, and each heapify operation costs `O(log n)`. Its auxiliary space complexity is `O(1)` because it sorts in place.

The benchmark results show that all three sorting algorithms scale roughly according to their expected theoretical behavior. In this Python implementation, Quicksort and Merge Sort were faster than Heapsort on the tested input sizes, mostly because their recursive list operations are efficient in Python and the Quicksort implementation uses a middle pivot. Heapsort remains theoretically strong because it guarantees `O(n log n)` even in the worst case and uses constant auxiliary space.

The priority queue uses an array-backed max-heap. `insert`, `extract_max`, `increase_key`, and `decrease_key` each run in `O(log n)`, while `is_empty` runs in `O(1)`.
