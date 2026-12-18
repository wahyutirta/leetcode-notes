# 11. Container With Most Water (Medium)
# https://leetcode.com/problems/container-with-most-water/
#
# Problem (in my words):
#   I get an array height. Each value is a vertical line at its index. Two
#   lines and the x-axis make a container. I return the largest amount of
#   water that one container can hold.
#   Example: [1,8,6,2,5,4,8,3,7] -> 49
#   Example: [1,1] -> 1
#   Limits: 2 <= n <= 10^5
#           0 <= height[i] <= 10^4
#
# Keywords -> what to loop:
#   "two lines"   -> two pointers start at the two ends.
#   "most water"  -> I move the pointer of the shorter line, until the
#                    pointers meet.

# 11. Container With Most Water: Python version of 0011-container-with-most-water.java (same approach)
# Claude's solution, not mine. I only read the proof. Write it again myself later.
from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        best = 0

        while left < right:
            width = right - left
            water = min(height[left], height[right]) * width
            best = max(best, water)

            # move the shorter line: each other container with it is narrower and not higher
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert s.maxArea([1, 1]) == 1
    assert s.maxArea([4, 3, 2, 1, 4]) == 16
    assert s.maxArea([1, 2, 1]) == 2
    assert s.maxArea([0, 0]) == 0
    # the best pair is in the middle, not at the ends
    assert s.maxArea([1, 9, 9, 1]) == 9
    print("11 Container With Most Water: all tests passed")
