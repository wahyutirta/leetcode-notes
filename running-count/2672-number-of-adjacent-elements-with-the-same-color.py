# 2672. Number of Adjacent Elements With the Same Color (Medium)
# https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/
#
# Problem (in my words):
#   I get an array of n zeros (0 = no color) and a list of queries
#   [index, color]. Each query paints one position. After each query, I
#   return the number of neighbor pairs with the same color, in the full
#   array.
#   Example: n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]] -> [0,1,1,0,2]
#   Example: n = 1, queries = [[0,100000]] -> [0]
#   Limits: 1 <= n <= 10^5
#           1 <= queries.length <= 10^5
#           0 <= index <= n - 1, 1 <= color <= 10^5
#
# Keywords -> what to loop:
#   "queries", "after each query"  -> one step for each query, not for the array.
#   "adjacent"                     -> only the two neighbors of the painted position can
#                                     change.

# 2672. Number of Adjacent Elements With the Same Color: Python version of 2672-number-of-adjacent-elements-with-the-same-color.java (same approach)
from typing import List


class Solution:
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        colors = [0] * n
        answer = []

        # one count for the full array. It stays between queries.
        pairs = 0

        for pos, color in queries:
            old = colors[pos]
            # the same color again: no pair changes
            if color == old:
                answer.append(pairs)
                continue
            # 1. before the paint: take away the old pairs (0 is not a color)
            if old != 0:
                if pos > 0 and colors[pos - 1] == old:
                    pairs = pairs - 1
                if pos < n - 1 and colors[pos + 1] == old:
                    pairs = pairs - 1
            # 2. paint
            colors[pos] = color
            # 3. after the paint: add the new pairs
            if pos > 0 and colors[pos - 1] == color:
                pairs = pairs + 1
            if pos < n - 1 and colors[pos + 1] == color:
                pairs = pairs + 1
            answer.append(pairs)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.colorTheArray(4, [[0, 2], [1, 2], [3, 1], [1, 1], [2, 1]]) == [0, 1, 1, 0, 2]
    assert s.colorTheArray(1, [[0, 100000]]) == [0]
    # the same color again: the count does not change
    assert s.colorTheArray(2, [[0, 1], [1, 1], [1, 1]]) == [0, 1, 1]
    # a paint breaks an old pair only if the pair existed
    assert s.colorTheArray(5, [[0, 1], [1, 1], [3, 2], [3, 3]]) == [0, 1, 1, 1]
    # a pair from an earlier query stays in the count
    assert s.colorTheArray(4, [[0, 5], [1, 5], [3, 7]]) == [0, 1, 1]
    # one paint breaks two pairs
    assert s.colorTheArray(3, [[0, 1], [1, 1], [2, 1], [1, 2]]) == [0, 1, 2, 0]
    print("2672 Number of Adjacent Elements With the Same Color: all tests passed")
