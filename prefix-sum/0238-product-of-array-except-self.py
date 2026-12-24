# 238. Product of Array Except Self (Medium)
# https://leetcode.com/problems/product-of-array-except-self/
#
# Problem (in my words):
#   I get an array nums. For each index i, I return the product of all the
#   numbers except nums[i]. I cannot use division, and the time must be
#   O(n).
#   Example: [1,2,3,4] -> [24,12,8,6]
#   Example: [-1,1,0,-3,3] -> [0,0,9,0,0]
#   Limits: 2 <= nums.length <= 10^5
#           -30 <= nums[i] <= 30
#           each answer fits in a 32-bit int
#           LeetCode asks for O(n) and no division
#
# Keywords -> what to loop:
#   "except self"       -> the product before i times the product after i.
#                          Neither one includes nums[i].
#   "without division"  -> a 0 breaks a division. Before and after need no
#                          special case for 0.
#   "O(n)"              -> two passes: left to right for the product before,
#                          right to left for the product after.

# 238. Product of Array Except Self: Python version of 0238-product-of-array-except-self.java (same approach)
from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before_point = [0] * len(nums)
        result = [0] * len(nums)

        # the product before i, without nums[i]. Start at 1: nothing is before index 0.
        for i in range(len(nums)):
            if i == 0:
                before_point[i] = 1
            else:
                before_point[i] = before_point[i - 1] * nums[i - 1]

        # right to left: first use the product after i, then multiply nums[i] into it for i - 1
        right_multiply = 1
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                result[i] = before_point[i]
                right_multiply = right_multiply * nums[i]
            else:
                result[i] = before_point[i] * right_multiply
                right_multiply = right_multiply * nums[i]
        return result


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert s.productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    # two numbers
    assert s.productExceptSelf([2, 3]) == [3, 2]
    assert s.productExceptSelf([0, 4]) == [4, 0]
    # two zeros: every answer is 0
    assert s.productExceptSelf([0, 0, 2]) == [0, 0, 0]
    # negative numbers
    assert s.productExceptSelf([-1, -2, -3]) == [6, 3, 2]
    print("238 Product of Array Except Self: all tests passed")
