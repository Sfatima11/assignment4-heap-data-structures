"""
Heapsort implementation for Assignment 4.

This module implements Heapsort using an array-based max-heap.
The algorithm sorts the input list in ascending order in-place and also
returns the list for convenience.
"""

from __future__ import annotations

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def left_child(index: int) -> int:
    """Return the array index of the left child."""
    return 2 * index + 1


def right_child(index: int) -> int:
    """Return the array index of the right child."""
    return 2 * index + 2


def max_heapify(array: MutableSequence[T], heap_size: int, root_index: int) -> None:
    """
    Restore the max-heap property for the subtree rooted at root_index.

    Args:
        array: List-like container containing heap elements.
        heap_size: Number of active heap elements in array.
        root_index: Index where heap repair should begin.

    Time complexity: O(log n), because an element may move down one level
    at a time until it reaches a leaf.
    Space complexity: O(1), excluding the input array.
    """
    largest = root_index
    left = left_child(root_index)
    right = right_child(root_index)

    if left < heap_size and array[left] > array[largest]:
        largest = left

    if right < heap_size and array[right] > array[largest]:
        largest = right

    if largest != root_index:
        array[root_index], array[largest] = array[largest], array[root_index]
        max_heapify(array, heap_size, largest)


def build_max_heap(array: MutableSequence[T]) -> None:
    """
    Convert an unordered array into a valid max-heap.

    Time complexity: O(n), not O(n log n), because most nodes are near
    the leaves and require little or no heapify work.
    """
    heap_size = len(array)
    for index in range(heap_size // 2 - 1, -1, -1):
        max_heapify(array, heap_size, index)


def heapsort(array: MutableSequence[T]) -> MutableSequence[T]:
    """
    Sort the array in ascending order using Heapsort.

    Steps:
        1. Build a max-heap from the input array.
        2. Repeatedly swap the maximum item at index 0 with the last
           active heap item.
        3. Shrink the heap and restore the max-heap property.

    Time complexity: O(n log n) in best, average, and worst cases.
    Space complexity: O(1) auxiliary space for in-place sorting.
    """
    build_max_heap(array)

    for end_index in range(len(array) - 1, 0, -1):
        array[0], array[end_index] = array[end_index], array[0]
        max_heapify(array, end_index, 0)

    return array


def is_sorted(array: MutableSequence[T]) -> bool:
    """Return True if the array is sorted in nondecreasing order."""
    return all(array[i] <= array[i + 1] for i in range(len(array) - 1))


if __name__ == "__main__":
    sample = [42, 5, 16, 8, 23, 15, 4, 9]
    print("Original:", sample)
    heapsort(sample)
    print("Sorted:  ", sample)
    print("Correct: ", is_sorted(sample))
