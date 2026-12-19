# 703. Kth Largest Element in a Stream (Easy)
# https://leetcode.com/problems/kth-largest-element-in-a-stream/
#
# Problem (in my words):
#   I make a class. It gets a number k and a list of numbers. Then more
#   numbers come one at a time with add(val). After each add, I return the
#   k-th largest number of all the numbers so far. Equal numbers count
#   separately: in [8,7,7], the 2nd and the 3rd largest are both 7.
#   Example: KthLargest(3, [4,5,8,2]), add(3) -> 4, add(5) -> 5, add(10) -> 5,
#            add(9) -> 8, add(4) -> 8
#   Example: KthLargest(4, [7,7,7,7,8,3]), add(2) -> 7, add(10) -> 7, add(9) -> 7,
#            add(9) -> 8
#   Limits: 0 <= nums.length <= 10^4
#           1 <= k <= nums.length + 1
#           -10^4 <= nums[i], val <= 10^4
#           a maximum of 10^4 calls to add
#
# Keywords -> what to loop:
#   "k-th largest"                   -> a min-heap that keeps only the k largest numbers.
#                                       Its top is the answer.
#   "stream", "add"                  -> design a class: no loop in add. The constructor looks
#                                       at each number of nums one time.
#   "k <= nums.length + 1" (limits)  -> after the first add, there are always k numbers:
#                                       add always has an answer.

# 703. Kth Largest Element in a Stream: Python version of 0703-kth-largest-element-in-a-stream.java (same approach)
import heapq
from typing import List


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.max_size = k
        # a min-heap with the k largest numbers so far. Its top (storage[0]) is the k-th largest.
        self.storage = []
        for num in nums:
            if len(self.storage) != k:
                heapq.heappush(self.storage, num)
            # a number that is not bigger than the top can never be the answer
            elif self.storage[0] < num:
                heapq.heapreplace(self.storage, num)  # pop the top, then push num

    def add(self, val: int) -> int:
        if len(self.storage) == self.max_size and self.storage[0] < val:
            heapq.heapreplace(self.storage, val)
        elif len(self.storage) < self.max_size:
            # at the start, the heap can have k - 1 numbers
            heapq.heappush(self.storage, val)
        return self.storage[0]


if __name__ == "__main__":
    def run(k, nums, vals):
        s = KthLargest(k, nums)
        return [s.add(v) for v in vals]

    # LeetCode examples
    assert run(3, [4, 5, 8, 2], [3, 5, 10, 9, 4]) == [4, 5, 5, 8, 8]
    assert run(4, [7, 7, 7, 7, 8, 3], [2, 10, 9, 9]) == [7, 7, 7, 8]
    # nums is empty, k = 1
    assert run(1, [], [-3, -2, -4, 0, 4]) == [-3, -2, -2, 0, 4]
    # k = nums.length + 1: the first add fills the heap
    assert run(2, [0], [-1, 1, -2, -4, 3]) == [-1, 0, 0, 0, 1]
    # equal numbers count separately
    assert run(3, [7, 7], [8]) == [7]
    print("703 Kth Largest Element in a Stream: all tests passed")
