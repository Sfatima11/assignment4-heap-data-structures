"""
Empirical comparison of Heapsort, Quicksort, and Merge Sort.

Run:
    python benchmark.py

The script prints average execution times for sorted, reverse-sorted,
and random integer lists. It uses only the Python standard library.
"""

from __future__ import annotations

import random
import statistics
import time
from typing import Callable, Dict, List

from heapsort import heapsort, is_sorted


Sorter = Callable[[List[int]], List[int]]


def quicksort(array: List[int]) -> List[int]:
    """
    Functional Quicksort using the middle element as pivot.

    Average time complexity: O(n log n).
    Worst-case time complexity: O(n^2), although the middle-pivot choice
    avoids the classic already-sorted worst case of first-element pivot.
    Space complexity: O(n log n) average due to recursive list creation.
    """
    if len(array) <= 1:
        return array

    pivot = array[len(array) // 2]
    less = [value for value in array if value < pivot]
    equal = [value for value in array if value == pivot]
    greater = [value for value in array if value > pivot]
    return quicksort(less) + equal + quicksort(greater)


def merge_sort(array: List[int]) -> List[int]:
    """
    Recursive Merge Sort.

    Time complexity: O(n log n) in all cases.
    Space complexity: O(n) for temporary arrays.
    """
    if len(array) <= 1:
        return array

    middle = len(array) // 2
    left = merge_sort(array[:middle])
    right = merge_sort(array[middle:])
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    result: List[int] = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def heapsort_wrapper(array: List[int]) -> List[int]:
    copied = list(array)
    heapsort(copied)
    return copied


def generate_input(size: int, distribution: str) -> List[int]:
    if distribution == "sorted":
        return list(range(size))
    if distribution == "reverse":
        return list(range(size, 0, -1))
    if distribution == "random":
        rng = random.Random(42 + size)
        return [rng.randint(0, size * 10) for _ in range(size)]
    raise ValueError(f"Unknown distribution: {distribution}")


def time_sort(sorter: Sorter, data: List[int], repeats: int = 3) -> float:
    times: List[float] = []
    for _ in range(repeats):
        copied = list(data)
        start = time.perf_counter()
        result = sorter(copied)
        end = time.perf_counter()
        if not is_sorted(result):
            raise AssertionError(f"{sorter.__name__} failed to sort correctly")
        times.append(end - start)
    return statistics.mean(times)


def run_benchmark() -> List[Dict[str, str | int | float]]:
    sizes = [1000, 5000, 10000]
    distributions = ["sorted", "reverse", "random"]
    sorters: Dict[str, Sorter] = {
        "Heapsort": heapsort_wrapper,
        "Quicksort": quicksort,
        "Merge Sort": merge_sort,
    }

    rows: List[Dict[str, str | int | float]] = []
    for size in sizes:
        for distribution in distributions:
            data = generate_input(size, distribution)
            for sorter_name, sorter in sorters.items():
                elapsed = time_sort(sorter, data)
                rows.append(
                    {
                        "size": size,
                        "distribution": distribution,
                        "algorithm": sorter_name,
                        "seconds": elapsed,
                    }
                )
    return rows


def print_results(rows: List[Dict[str, str | int | float]]) -> None:
    print(f"{'Size':>7} | {'Distribution':>12} | {'Algorithm':>10} | {'Seconds':>10}")
    print("-" * 50)
    for row in rows:
        print(
            f"{row['size']:>7} | {row['distribution']:>12} | "
            f"{row['algorithm']:>10} | {row['seconds']:>10.6f}"
        )


if __name__ == "__main__":
    benchmark_rows = run_benchmark()
    print_results(benchmark_rows)
