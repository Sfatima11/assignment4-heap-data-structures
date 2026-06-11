"""
Array-based binary max-heap priority queue and scheduler simulation.

The scheduler uses highest-priority-first scheduling. A higher numeric
priority value means the task is more important. If priorities tie, the
scheduler chooses the earlier deadline. If deadlines also tie, it chooses
the earlier arrival time.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


@dataclass
class Task:
    """Represents a schedulable task."""

    task_id: str
    priority: int
    arrival_time: int
    deadline: int
    duration: int = 1
    description: str = ""

    def __post_init__(self) -> None:
        if self.duration <= 0:
            raise ValueError("Task duration must be positive.")


class MaxHeapPriorityQueue:
    """
    Priority queue implemented using an array-based binary max-heap.

    The heap array uses these index relationships:
        parent(i) = (i - 1) // 2
        left(i)   = 2i + 1
        right(i)  = 2i + 2

    A dictionary maps task_id to heap index, allowing priority updates in
    O(log n) after the task is found.
    """

    def __init__(self) -> None:
        self.heap: List[Task] = []
        self.position: Dict[str, int] = {}

    def __len__(self) -> int:
        return len(self.heap)

    def is_empty(self) -> bool:
        """Return True if the priority queue has no tasks."""
        return len(self.heap) == 0

    @staticmethod
    def _parent(index: int) -> int:
        return (index - 1) // 2

    @staticmethod
    def _left(index: int) -> int:
        return 2 * index + 1

    @staticmethod
    def _right(index: int) -> int:
        return 2 * index + 2

    @staticmethod
    def _is_higher_priority(first: Task, second: Task) -> bool:
        """
        Return True when first should be scheduled before second.

        Ordering rule:
        1. Higher priority value first.
        2. Earlier deadline first.
        3. Earlier arrival time first.
        4. Lexicographically smaller task_id for deterministic output.
        """
        return (
            first.priority,
            -first.deadline,
            -first.arrival_time,
            first.task_id,
        ) > (
            second.priority,
            -second.deadline,
            -second.arrival_time,
            second.task_id,
        )

    def _swap(self, i: int, j: int) -> None:
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.position[self.heap[i].task_id] = i
        self.position[self.heap[j].task_id] = j

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = self._parent(index)
            if self._is_higher_priority(self.heap[index], self.heap[parent]):
                self._swap(index, parent)
                index = parent
            else:
                break

    def _sift_down(self, index: int) -> None:
        size = len(self.heap)
        while True:
            left = self._left(index)
            right = self._right(index)
            best = index

            if left < size and self._is_higher_priority(self.heap[left], self.heap[best]):
                best = left
            if right < size and self._is_higher_priority(self.heap[right], self.heap[best]):
                best = right

            if best == index:
                break

            self._swap(index, best)
            index = best

    def insert(self, task: Task) -> None:
        """
        Insert a task while maintaining the heap property.

        Time complexity: O(log n), because the task can move up at most the
        height of the heap.
        """
        if task.task_id in self.position:
            raise KeyError(f"Task with id {task.task_id!r} already exists.")
        self.heap.append(task)
        self.position[task.task_id] = len(self.heap) - 1
        self._sift_up(len(self.heap) - 1)

    def peek_max(self) -> Optional[Task]:
        """Return the highest-priority task without removing it."""
        if self.is_empty():
            return None
        return self.heap[0]

    def extract_max(self) -> Task:
        """
        Remove and return the highest-priority task.

        Time complexity: O(log n), because the replacement root may move
        down at most the height of the heap.
        """
        if self.is_empty():
            raise IndexError("Cannot extract from an empty priority queue.")

        max_task = self.heap[0]
        last_task = self.heap.pop()
        del self.position[max_task.task_id]

        if self.heap:
            self.heap[0] = last_task
            self.position[last_task.task_id] = 0
            self._sift_down(0)

        return max_task

    def increase_key(self, task_id: str, new_priority: int) -> None:
        """
        Increase a task's priority and restore heap order.

        Time complexity: O(log n).
        """
        if task_id not in self.position:
            raise KeyError(f"Task id {task_id!r} not found.")
        index = self.position[task_id]
        if new_priority < self.heap[index].priority:
            raise ValueError("new_priority is lower; use decrease_key instead.")
        self.heap[index].priority = new_priority
        self._sift_up(index)

    def decrease_key(self, task_id: str, new_priority: int) -> None:
        """
        Decrease a task's priority and restore heap order.

        Time complexity: O(log n).
        """
        if task_id not in self.position:
            raise KeyError(f"Task id {task_id!r} not found.")
        index = self.position[task_id]
        if new_priority > self.heap[index].priority:
            raise ValueError("new_priority is higher; use increase_key instead.")
        self.heap[index].priority = new_priority
        self._sift_down(index)


def simulate_scheduler(tasks: List[Task]) -> List[Dict[str, int | str | bool]]:
    """
    Simulate non-preemptive highest-priority-first task scheduling.

    Tasks arrive over time. Whenever the processor is free, the scheduler
    selects the available task with the highest priority from the heap.

    Returns a list of schedule records containing start time, finish time,
    waiting time, turnaround time, and deadline status.
    """
    pending = sorted(tasks, key=lambda item: item.arrival_time)
    queue = MaxHeapPriorityQueue()
    time = 0
    index = 0
    completed: List[Dict[str, int | str | bool]] = []

    while index < len(pending) or not queue.is_empty():
        if queue.is_empty() and index < len(pending) and time < pending[index].arrival_time:
            time = pending[index].arrival_time

        while index < len(pending) and pending[index].arrival_time <= time:
            queue.insert(pending[index])
            index += 1

        task = queue.extract_max()
        start_time = time
        finish_time = start_time + task.duration
        waiting_time = start_time - task.arrival_time
        turnaround_time = finish_time - task.arrival_time
        missed_deadline = finish_time > task.deadline

        completed.append(
            {
                "task_id": task.task_id,
                "priority": task.priority,
                "arrival": task.arrival_time,
                "duration": task.duration,
                "deadline": task.deadline,
                "start": start_time,
                "finish": finish_time,
                "waiting": waiting_time,
                "turnaround": turnaround_time,
                "missed_deadline": missed_deadline,
            }
        )
        time = finish_time

    return completed


def demo_scheduler() -> None:
    """Run a sample scheduler simulation and print the results."""
    tasks = [
        Task("T1", priority=3, arrival_time=0, deadline=6, duration=2, description="Email processing"),
        Task("T2", priority=5, arrival_time=1, deadline=5, duration=1, description="Payment verification"),
        Task("T3", priority=2, arrival_time=2, deadline=9, duration=3, description="Report generation"),
        Task("T4", priority=4, arrival_time=3, deadline=7, duration=2, description="Customer support ticket"),
        Task("T5", priority=5, arrival_time=4, deadline=8, duration=1, description="Security alert"),
    ]

    results = simulate_scheduler(tasks)
    headers = ["Task", "Pri", "Arr", "Dur", "DDL", "Start", "Finish", "Wait", "Turn", "Missed"]
    print(" | ".join(headers))
    print("-" * 75)
    for row in results:
        print(
            f"{row['task_id']:>4} | {row['priority']:>3} | {row['arrival']:>3} | "
            f"{row['duration']:>3} | {row['deadline']:>3} | {row['start']:>5} | "
            f"{row['finish']:>6} | {row['waiting']:>4} | {row['turnaround']:>4} | "
            f"{str(row['missed_deadline']):>6}"
        )


if __name__ == "__main__":
    demo_scheduler()
