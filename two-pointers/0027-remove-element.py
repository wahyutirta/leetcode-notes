# 27. Remove Element (Easy)
# https://leetcode.com/problems/remove-element/
#
# Problem (in my words):
#   I get an array nums and a value val. In place, I move all values that
#   are not val to the start of nums. I return k, the number of these
#   values. The order can change.
#   Example: [3,2,2,3], val = 3 -> 2, nums starts with [2,2]
#   Example: [0,1,2,2,3,0,4,2], val = 2 -> 5, nums starts with 0,1,4,0,3 (any order)
#   Limits: 0 <= nums.length <= 100
#           0 <= nums[i] <= 50
#           0 <= val <= 100
#
# Keywords -> what to loop:
#   "in place", "remove"  -> one pointer reads each value, and one pointer writes
#                            the values that I keep.

# 27. Remove Element: Python version of 0027-remove-element.java (same approach)
from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0  # next slot to fill
        j = 0  # looks for the next value to keep
        while j < len(nums) and i < len(nums):
            if nums[i] == val:
                if nums[j] == val:
                    j = j + 1
                else:
                    # swap the kept value into slot i
                    nums[i] = nums[j]
                    nums[j] = val
                    i = i + 1
            else:
                if i == j:
                    j = j + 1
                i = i + 1
        return i


if __name__ == "__main__":
    s = Solution()
    # LeetCode accepts the kept values in any order
    nums = [3, 2, 2, 3]
    k = s.removeElement(nums, 3)
    assert k == 2 and sorted(nums[:k]) == [2, 2]
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    k = s.removeElement(nums, 2)
    assert k == 5 and sorted(nums[:k]) == [0, 0, 1, 3, 4]
    nums = []
    assert s.removeElement(nums, 0) == 0
    nums = [1]
    assert s.removeElement(nums, 1) == 0
    nums = [4, 5]
    assert s.removeElement(nums, 9) == 2 and nums == [4, 5]
    print("27 Remove Element: all tests passed")
