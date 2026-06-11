# Assignment 4: Heap Data Structures: Implementation, Analysis, and Applications

**Student:** Abdul Hannan Quadri  
**Language:** Python 3  
**Topic:** Heapsort, Binary Heaps, Priority Queues, and Scheduling Applications

---

## 1. Overview

This assignment implements and analyzes heap-based algorithms and data structures. The first part implements Heapsort using an array-based max-heap. The second part implements a priority queue using a binary max-heap and applies it to a simple scheduler simulation.

The implementation focuses on clear code, correct heap operations, and realistic complexity analysis. The project also includes a benchmark script that compares Heapsort with Quicksort and Merge Sort on sorted, reverse-sorted, and random input distributions.

---

## 2. Heapsort Implementation

Heapsort is a comparison-based sorting algorithm that uses a binary heap. This implementation uses a max-heap, where every parent node is greater than or equal to its children.

The array representation avoids the need for explicit tree nodes. For an element at index `i`:

- Left child index: `2i + 1`
- Right child index: `2i + 2`
- Parent index: `(i - 1) // 2`

The algorithm follows three main steps:

1. Build a max-heap from the input array.
2. Swap the maximum element at the root with the last active element.
3. Reduce the active heap size and call `max_heapify` to restore the heap property.

After repeating this process, the array is sorted in ascending order.

### Important Functions

| Function | Purpose |
|---|---|
| `max_heapify(array, heap_size, root_index)` | Restores the heap property below a given root |
| `build_max_heap(array)` | Converts an unordered array into a max-heap |
| `heapsort(array)` | Sorts the array in ascending order in place |
| `is_sorted(array)` | Verifies correctness after sorting |

---

## 3. Heapsort Time Complexity Analysis

### Build-Max-Heap

The heap is built by calling `max_heapify` on each non-leaf node from the bottom up. A simple but loose analysis might suggest `O(n log n)`, because there are `n` elements and heapify can cost `O(log n)`. However, the tighter analysis is `O(n)` because most nodes are near the bottom of the heap and require little movement.

Therefore:

**Build heap complexity: `O(n)`**

### Extraction Phase

After the max-heap is built, Heapsort repeatedly extracts the maximum element. Each extraction swaps the root with the last active element and calls `max_heapify` on the root.

There are `n - 1` extractions. Each heapify operation costs `O(log n)` in the worst case.

Therefore:

**Extraction complexity: `O(n log n)`**

### Overall Time Complexity

Combining both phases:

`O(n) + O(n log n) = O(n log n)`

| Case | Time Complexity | Reason |
|---|---:|---|
| Best case | `O(n log n)` | Heapsort still builds a heap and performs repeated heapify operations |
| Average case | `O(n log n)` | Each extraction requires logarithmic heap repair on average |
| Worst case | `O(n log n)` | Heap height is logarithmic and there are `n` removals |

### Why Heapsort is `O(n log n)` in All Cases

Unlike algorithms such as Quicksort, Heapsort does not depend heavily on pivot selection or input distribution. Even if the input is already sorted or reverse-sorted, the algorithm still performs heap construction and repeated extraction. Since the heap height is `log n`, each major repair operation is bounded by `O(log n)`. This gives Heapsort a guaranteed `O(n log n)` upper bound for all input cases.

---

## 4. Heapsort Space Complexity

The implementation sorts the array in place. Apart from a few variables used for indices and swaps, it does not allocate an additional array.

**Auxiliary space complexity: `O(1)`**

One detail is that the provided `max_heapify` implementation is recursive, which may use up to `O(log n)` call stack space in the deepest case. If rewritten iteratively, the strict auxiliary space would be `O(1)`. In practical terms, the algorithm does not require a second array like Merge Sort does.

---

## 5. Empirical Comparison with Quicksort and Merge Sort

The benchmark script compares:

- Heapsort
- Quicksort
- Merge Sort

The tests use three input distributions:

- Sorted input
- Reverse-sorted input
- Random input

The benchmark uses input sizes of 1,000, 5,000, and 10,000 elements. Each result is the average of three runs.

### Benchmark Results

| Size | Distribution | Heapsort | Quicksort | Merge Sort |
|---:|---|---:|---:|---:|
| 1,000 | Sorted | 0.002336 | 0.000626 | 0.000865 |
| 1,000 | Reverse | 0.001840 | 0.000602 | 0.000764 |
| 1,000 | Random | 0.002470 | 0.000962 | 0.001128 |
| 5,000 | Sorted | 0.013801 | 0.003667 | 0.004210 |
| 5,000 | Reverse | 0.012283 | 0.003534 | 0.004479 |
| 5,000 | Random | 0.013072 | 0.005369 | 0.006707 |
| 10,000 | Sorted | 0.029556 | 0.007786 | 0.009164 |
| 10,000 | Reverse | 0.026370 | 0.008277 | 0.009410 |
| 10,000 | Random | 0.029388 | 0.011307 | 0.014794 |

### Observed Results

The results show that all algorithms become slower as input size increases, which matches the expected `O(n log n)` behavior for these implementations under normal conditions.

In this benchmark, Quicksort is the fastest algorithm. This does not mean Quicksort is always theoretically superior. The implementation uses a middle pivot, which avoids the classic worst case for already sorted input that occurs when a poor pivot such as the first element is always selected. However, Quicksort still has a theoretical worst-case time complexity of `O(n^2)`.

Merge Sort is also faster than Heapsort in the experiment. This is expected in many Python implementations because Merge Sort accesses memory sequentially and the recursive list operations can perform well for these input sizes. The tradeoff is that Merge Sort requires `O(n)` extra space.

Heapsort is slower in this Python benchmark, but it has two important strengths:

1. It guarantees `O(n log n)` time complexity even in the worst case.
2. It can sort in place with very low auxiliary memory overhead.

---

## 6. Priority Queue Design

### Data Structure Choice

The priority queue is implemented with an array-based binary max-heap. This is the most practical representation for a binary heap because it avoids explicit node objects and uses simple index arithmetic to find parents and children.

A list is suitable because:

- It provides `O(1)` access by index.
- It stores heap elements compactly.
- Parent-child relationships are easy to compute.
- Insert and extract operations are efficient.

### Task Class Design

Each task is represented by a `Task` class with these fields:

| Field | Meaning |
|---|---|
| `task_id` | Unique identifier for the task |
| `priority` | Numeric priority value |
| `arrival_time` | Time when the task becomes available |
| `deadline` | Time by which the task should finish |
| `duration` | Amount of processing time required |
| `description` | Optional explanation of the task |

### Max-Heap or Min-Heap Choice

The scheduler uses a **max-heap** because the selected scheduling policy is highest-priority-first. In this design, a larger priority number means the task is more important.

Tie-breaking rules are:

1. Higher priority first.
2. Earlier deadline first.
3. Earlier arrival time first.
4. Smaller task ID for deterministic output.

---

## 7. Priority Queue Core Operations

| Operation | Description | Time Complexity |
|---|---|---:|
| `insert(task)` | Adds a task and moves it upward if needed | `O(log n)` |
| `extract_max()` | Removes and returns the highest-priority task | `O(log n)` |
| `increase_key(task_id, new_priority)` | Raises a task priority and sifts it upward | `O(log n)` |
| `decrease_key(task_id, new_priority)` | Lowers a task priority and sifts it downward | `O(log n)` |
| `is_empty()` | Checks whether the heap contains tasks | `O(1)` |

A dictionary named `position` maps each `task_id` to its current heap index. This allows the implementation to locate a task quickly before increasing or decreasing its priority.

---

## 8. Scheduler Simulation

The scheduler simulation is non-preemptive. This means once a task starts running, it runs until completion. At each scheduling decision, the algorithm selects the available task with the highest priority.

### Simulation Steps

1. Sort tasks by arrival time.
2. Add all tasks that have arrived by the current time into the priority queue.
3. Extract the highest-priority task.
4. Run the task to completion.
5. Record start time, finish time, waiting time, turnaround time, and deadline status.
6. Repeat until all tasks are completed.

### Sample Scheduler Output

| Task | Priority | Arrival | Duration | Deadline | Start | Finish | Waiting | Turnaround | Missed Deadline |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| T1 | 3 | 0 | 2 | 6 | 0 | 2 | 0 | 2 | False |
| T2 | 5 | 1 | 1 | 5 | 2 | 3 | 1 | 2 | False |
| T4 | 4 | 3 | 2 | 7 | 3 | 5 | 0 | 2 | False |
| T5 | 5 | 4 | 1 | 8 | 5 | 6 | 1 | 2 | False |
| T3 | 2 | 2 | 3 | 9 | 6 | 9 | 4 | 7 | False |

### Scheduling Analysis

The schedule shows that the system correctly selects the highest-priority available task. At time 0, only `T1` has arrived, so it runs first. After `T1` finishes, `T2` has arrived and has the highest priority, so it runs next. Later, `T5` also has high priority, but it cannot run before it arrives.

This demonstrates an important real-world scheduling point: priority only matters among tasks that are already available. A future high-priority task cannot be selected before its arrival time.

---

## 9. Real-World Applications

Heap-based priority queues are useful in many systems, including:

- CPU scheduling
- Emergency room patient triage
- Network packet scheduling
- Event simulation systems
- Dijkstra's shortest path algorithm
- Job processing queues
- Operating system interrupt handling

Heaps are a strong choice when the system frequently needs to insert tasks and repeatedly remove the highest-priority task.

---

## 10. Conclusion

This project demonstrates the practical use of heaps in both sorting and priority queue applications. Heapsort gives reliable `O(n log n)` performance and low memory usage. The binary heap priority queue supports efficient scheduling operations, with `O(log n)` insertion, extraction, and priority updates.

The benchmark confirms that implementation details and programming language behavior can affect practical running time. Quicksort and Merge Sort were faster in the tested Python environment, but Heapsort remains valuable because of its predictable worst-case complexity and in-place behavior.
