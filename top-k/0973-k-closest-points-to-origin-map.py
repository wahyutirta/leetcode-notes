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
#   "k closest"               -> a heap of the distances, and a map: distance -> deque of
#                                points. One poll for each point.
#   "distance to the origin"  -> Math.sqrt as a double (my first idea). x*x + y*y as an
#                                int also works.
#   equal distances           -> the heap holds the distance one time for each point.

# 973. K Closest Points to Origin: Python version of 0973-k-closest-points-to-origin-map.java (same approach)
import heapq
import math
from collections import deque
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # the heap holds the distance one time for each point
        p = []
        # distance -> the points at this distance. Equal distances share one deque.
        map_distance = {}
        result = []

        for point in points:
            distance = self.euclidean_distance(point[0], point[1])
            item = map_distance.get(distance)
            if item is None:
                item = deque()
                map_distance[distance] = item
            item.append(point)
            heapq.heappush(p, distance)

        # one poll for each point: each poll matches one point in the deque
        for _ in range(k):
            min_distance = heapq.heappop(p)
            result.append(map_distance[min_distance].popleft())
        return result

    def euclidean_distance(self, x: int, y: int) -> float:
        return math.sqrt(x * x + y * y)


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
    print("973 K Closest Points to Origin (map version): all tests passed")
