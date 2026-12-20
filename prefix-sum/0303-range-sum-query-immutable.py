# 303. Range Sum Query - Immutable (Easy)
# https://leetcode.com/problems/range-sum-query-immutable/
#
# Problem (in my words):
#   I make a class that gets an array nums. The array never changes. Then
#   sumRange(left, right) is called many times. Each call returns the sum
#   of nums[left] to nums[right], with the two ends included.
#   Example: NumArray([-2,0,3,-5,2,-1]), sumRange(0,2) -> 1, sumRange(2,5) -> -1,
#            sumRange(0,5) -> -3
#   Limits: 1 <= nums.length <= 10^4
#           -10^5 <= nums[i] <= 10^5
#           0 <= left <= right < nums.length
#           a maximum of 10^4 calls to sumRange
#
# Keywords -> what to loop:
#   "Immutable"                        -> the array never changes, so I do the work one time,
#                                         in the constructor.
#   "sum of a range"                   -> prefix sums: one loop over nums in the constructor,
#                                         and no loop in sumRange.
#   10^4 calls, 10^4 numbers (limits)  -> a loop in each call is about 10^8 steps: too slow.

# 303. Range Sum Query - Immutable: Python version of 0303-range-sum-query-immutable.java (same approach)
from typing import List


class NumArray:
    ITEM_POS = 0
    SUM_POS = 1

    def __init__(self, nums: List[int]):
        # slot 0 is [0, 0]: the sum of no numbers. Slot i + 1 is [nums[i], the sum of nums[0..i]].
        self.storage = [[0, 0]]
        for i in range(len(nums)):
            # the sum before nums[i] is in slot i
            prev_row = self.storage[i]
            self.storage.append([nums[i], nums[i] + prev_row[self.SUM_POS]])

    def sumRange(self, left: int, right: int) -> int:
        # the sum before left is in slot left. The sum up to right is in slot right + 1.
        left_row = self.storage[left]
        right_row = self.storage[right + 1]
        return right_row[self.SUM_POS] - left_row[self.SUM_POS]


if __name__ == "__main__":
    # LeetCode example
    s = NumArray([-2, 0, 3, -5, 2, -1])
    assert s.sumRange(0, 2) == 1
    assert s.sumRange(2, 5) == -1
    assert s.sumRange(0, 5) == -3
    # left = 0 and left = right
    assert s.sumRange(0, 0) == -2
    assert s.sumRange(3, 3) == -5
    # one number
    assert NumArray([5]).sumRange(0, 0) == 5
    # the largest sum: 10^4 * 10^5 = 10^9 fits in an int
    assert NumArray([100000] * 10000).sumRange(0, 9999) == 10 ** 9
    print("303 Range Sum Query - Immutable: all tests passed")
