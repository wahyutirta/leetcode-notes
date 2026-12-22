# 1046. Last Stone Weight (Easy)
# https://leetcode.com/problems/last-stone-weight/
#
# Problem (in my words):
#   I get the weights of some stones. In each turn, I take the two heaviest
#   stones and smash them together. If the two weights are equal, both
#   stones are destroyed. If not, the lighter stone is destroyed, and the
#   heavier stone gets the difference as its new weight. At the end, a
#   maximum of one stone is left. I return its weight, or 0 if none is left.
#   Example: [2,7,4,1,8,1] -> 1
#   Example: [1] -> 1
#   Limits: 1 <= stones.length <= 30
#           1 <= stones[i] <= 1000
#
# Keywords -> what to loop:
#   "the two heaviest", each turn  -> a max-heap: poll() two times in each turn.
#   "a maximum of one stone"       -> while the heap has 2 or more stones. Each turn removes
#                                     at least one stone, so the loop stops.
#   "equal: both are destroyed"    -> add the difference only if it is more than 0.

# 1046. Last Stone Weight: Python version of 1046-last-stone-weight.java (same approach)
import heapq
from typing import List


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Python has only a min-heap: store -weight, so the heaviest stone is on top
        max_weight_heap = []
        for stone in stones:
            heapq.heappush(max_weight_heap, -stone)

        # each turn smashes the two heaviest stones
        while len(max_weight_heap) >= 2:
            first_stone = -heapq.heappop(max_weight_heap)
            second_stone = -heapq.heappop(max_weight_heap)
            what_left = abs(first_stone - second_stone)
            # equal stones: both are destroyed, and nothing goes back
            if what_left > 0:
                heapq.heappush(max_weight_heap, -what_left)

        return 0 if not max_weight_heap else -max_weight_heap[0]


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.lastStoneWeight([2, 7, 4, 1, 8, 1]) == 1
    assert s.lastStoneWeight([1]) == 1
    # equal stones: nothing is left
    assert s.lastStoneWeight([2, 2]) == 0
    assert s.lastStoneWeight([10, 4, 2, 10]) == 2
    assert s.lastStoneWeight([3, 7, 2]) == 2
    print("1046 Last Stone Weight: all tests passed")
