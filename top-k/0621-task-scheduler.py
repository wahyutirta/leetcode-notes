# 621. Task Scheduler (Medium)
# https://leetcode.com/problems/task-scheduler/
#
# Problem (in my words):
#   I get a list of tasks (letters A to Z) and a number n. Each task takes
#   one unit of time. Two runs of the same letter must have at least n units
#   of time between them. In each unit, the CPU runs one task or stays idle.
#   I return the smallest number of units that finishes all the tasks.
#   Example: tasks = [A,A,A,B,B,B], n = 2 -> 8   (A B idle A B idle A B)
#   Example: tasks = [A,C,A,B,D,B], n = 1 -> 6
#   Example: tasks = [A,A,A,B,B,B], n = 3 -> 10
#   Limits: 1 <= tasks.length <= 10^4
#           each task is an uppercase letter
#           0 <= n <= 100
#
# Keywords -> what to loop:
#   "at least n units between"  -> a waiting queue: a task waits until its ready box
#                                  (the box where it ran + n + 1).
#   "the least time"            -> run the task with the most left first: a max-heap of
#                                  counts. The letter does not matter.
#   "idle"                      -> a box can be empty. Jump over the empty boxes, or use the
#                                  formula: max(tasks, (most - 1) * (n + 1) + ties).

# 621. Task Scheduler: Python version of 0621-task-scheduler.java (same approach)
import heapq
from collections import deque
from typing import List


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_counter = [0] * 26
        # the box that we fill now
        num = 0
        for task in tasks:
            task_counter[ord(task) - ord("A")] += 1

        # the counts in a max-heap. Python has only a min-heap, so store -count.
        heap = [-c for c in task_counter if c > 0]
        heapq.heapify(heap)

        # each waiting item: (count left, ready box). The front is always ready first.
        task_waiting_queue = deque()

        while True:
            num = num + 1

            # nothing can run: jump over the empty boxes to the next ready box
            if not heap:
                num = task_waiting_queue[0][1]

            while task_waiting_queue and task_waiting_queue[0][1] <= num:
                heapq.heappush(heap, -task_waiting_queue.popleft()[0])

            current_task = -heapq.heappop(heap)
            task_left = current_task - 1

            # a finished task does not wait
            if task_left > 0:
                task_waiting_queue.append((task_left, num + n + 1))

            if not heap and not task_waiting_queue:
                break

        return num


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.leastInterval(list("AAABBB"), 2) == 8
    assert s.leastInterval(list("ACABDB"), 1) == 6
    assert s.leastInterval(list("AAABBB"), 3) == 10
    # n = 0: no idle
    assert s.leastInterval(list("AAABBB"), 0) == 6
    # one task type: (count - 1) * (n + 1) + 1
    assert s.leastInterval(list("AAAA"), 2) == 10
    # many different tasks: no idle
    assert s.leastInterval(list("AAABCDEF"), 2) == 8
    print("621 Task Scheduler: all tests passed")
