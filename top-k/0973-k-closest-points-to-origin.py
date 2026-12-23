# 973. K Closest Points to Origin (Medium)
# https://leetcode.com/problems/k-closest-points-to-origin/
#
# Problem (in my words):
#   I get a list of points [x, y] on a plane and a number k. I return the k
#   points that are nearest to the origin (0, 0). The distance is the normal
#   straight-line distance. The k points can be in any order.
#   Example: points = [[1,3],[-2,2]], k = 1 -> [[-2,2]]
#   Example: points = [[3,3],[5,-1],[-2,4]], k = 2 -> [[3,3],[-2,4]]   (any order)
#   Limits: 1 <= k <= points.length <= 10^4
#           -10^4 <= x, y <= 10^4
#
# Keywords -> what to loop:
#   "k closest"               -> a heap ordered by the distance. poll() k times.
#   "distance to the origin"  -> compare x*x + y*y as an int (a maximum of 2 * 10^8).
#                                The square root is not necessary.
#   "any order"               -> the order of the k points does not matter.

# 973. K Closest Points to Origin: Python version of 0973-k-closest-points-to-origin.java (same approach)
import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # a min-heap of (x*x + y*y, index). A tuple compares by its first value first.
        # The index breaks ties, so the heap never compares two lists.
        p = []
        for i, (x, y) in enumerate(points):
            heapq.heappush(p, (x * x + y * y, i))

        # the k nearest points come out first. Equal distances are no problem: each point is its own item.
        result = []
        for _ in range(k):
            _, i = heapq.heappop(p)
            result.append(points[i])
        return result


if __name__ == "__main__":
    s = Solution()

    def same(got, want):
        return sorted(map(tuple, got)) == sorted(map(tuple, want))

    # LeetCode examples (any order)
    assert same(s.kClosest([[1, 3], [-2, 2]], 1), [[-2, 2]])
    assert same(s.kClosest([[3, 3], [5, -1], [-2, 4]], 2), [[3, 3], [-2, 4]])
    # equal distances: both points come back, and nothing crashes
    assert same(s.kClosest([[1, 0], [-1, 0]], 2), [[1, 0], [-1, 0]])
    assert same(s.kClosest([[1, 0], [0, 1], [3, 3]], 3), [[1, 0], [0, 1], [3, 3]])
    print("973 K Closest Points to Origin (heap of points): all tests passed")
