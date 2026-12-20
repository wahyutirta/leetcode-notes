# 724. Find Pivot Index (Easy)
# https://leetcode.com/problems/find-pivot-index/
#
# Problem (in my words):
#   I get an array nums. A pivot index is an index where the sum of all
#   numbers to its left equals the sum of all numbers to its right. The
#   number at the pivot is in neither sum. At an edge, the empty side has
#   the sum 0. I return the leftmost pivot index, or -1.
#   Example: [1,7,3,6,5,6] -> 3   (1 + 7 + 3 = 11 = 5 + 6)
#   Example: [1,2,3] -> -1
#   Example: [2,1,-1] -> 0   (left: nothing = 0, right: 1 + (-1) = 0)
#   Limits: 1 <= nums.length <= 10^4
#           -1000 <= nums[i] <= 1000
#
# Keywords -> what to loop:
#   "sum to the left", "sum to the right"  -> two sums: the sum before i and the sum after i.
#                                             Neither includes nums[i].
#   "leftmost"                             -> I check from left to right and stop at the first match.

# 724. Find Pivot Index: Python version of 0724-find-pivot-index.java (same approach)
from typing import List


class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        # each row: [nums[i], the sum after i, the sum before i]. The two sums do not include nums[i].
        item_pos = 0
        left_to_right_pos = 2
        right_to_left_pos = 1
        n = len(nums)
        array_nums = [[0, 0, 0] for _ in range(n + 1)]

        # right to left: the sum after i = the sum after i + 1 + nums[i + 1]
        for i in range(n - 1, -1, -1):
            row = array_nums[i]
            row[item_pos] = nums[i]
            if i == n - 1:
                row[right_to_left_pos] = 0
            else:
                prev_row = array_nums[i + 1]
                row[right_to_left_pos] = prev_row[right_to_left_pos] + prev_row[item_pos]

        # left to right: the sum before i = the sum before i - 1 + nums[i - 1].
        # The check is in this loop, so the first match is the leftmost pivot.
        for i in range(n):
            row = array_nums[i]
            if i == 0:
                row[left_to_right_pos] = 0
            else:
                prev_row = array_nums[i - 1]
                row[left_to_right_pos] = prev_row[left_to_right_pos] + prev_row[item_pos]
            if row[right_to_left_pos] == row[left_to_right_pos]:
                return i
        return -1


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.pivotIndex([1, 7, 3, 6, 5, 6]) == 3
    assert s.pivotIndex([1, 2, 3]) == -1
    assert s.pivotIndex([2, 1, -1]) == 0
    # many pivots: return the leftmost
    assert s.pivotIndex([0, 0, 0]) == 0
    # one number: the two sides are empty
    assert s.pivotIndex([5]) == 0
    # negative numbers
    assert s.pivotIndex([-1, -1, -1, -1, -1, 0]) == 2
    print("724 Find Pivot Index: all tests passed")
