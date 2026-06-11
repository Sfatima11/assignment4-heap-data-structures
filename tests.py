"""Basic correctness tests for the assignment code."""

from heapsort import heapsort, is_sorted
from priority_queue import MaxHeapPriorityQueue, Task, simulate_scheduler


def test_heapsort() -> None:
    cases = [
        [],
        [1],
        [3, 2, 1],
        [1, 2, 3],
        [5, -1, 5, 0, 2, 2],
    ]
    for case in cases:
        expected = sorted(case)
        heapsort(case)
        assert case == expected
        assert is_sorted(case)


def test_priority_queue_order() -> None:
    queue = MaxHeapPriorityQueue()
    queue.insert(Task("A", priority=2, arrival_time=0, deadline=10))
    queue.insert(Task("B", priority=5, arrival_time=0, deadline=8))
    queue.insert(Task("C", priority=5, arrival_time=0, deadline=6))
    assert queue.extract_max().task_id == "C"
    assert queue.extract_max().task_id == "B"
    assert queue.extract_max().task_id == "A"


def test_key_updates() -> None:
    queue = MaxHeapPriorityQueue()
    queue.insert(Task("A", priority=2, arrival_time=0, deadline=10))
    queue.insert(Task("B", priority=4, arrival_time=0, deadline=8))
    queue.increase_key("A", 6)
    assert queue.extract_max().task_id == "A"
    queue.decrease_key("B", 1)
    assert queue.extract_max().task_id == "B"


def test_scheduler() -> None:
    tasks = [
        Task("T1", 1, arrival_time=0, deadline=5, duration=2),
        Task("T2", 5, arrival_time=0, deadline=3, duration=1),
    ]
    result = simulate_scheduler(tasks)
    assert result[0]["task_id"] == "T2"
    assert result[1]["task_id"] == "T1"


if __name__ == "__main__":
    test_heapsort()
    test_priority_queue_order()
    test_key_updates()
    test_scheduler()
    print("All tests passed.")
