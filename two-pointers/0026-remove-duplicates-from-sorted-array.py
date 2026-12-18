# 26. Remove Duplicates from Sorted Array (Easy)
# https://leetcode.com/problems/remove-duplicates-from-sorted-array/
#
# Problem (in my words):
#   I get a sorted array nums. In place, I keep one copy of each value at
#   the start of nums, in the same order. I return k, the number of values
#   that I keep.
#   Example: [1,1,2] -> 2, nums starts with [1,2]
#   Example: [0,0,1,1,1,2,2,3,3,4] -> 5, nums starts with [0,1,2,3,4]
#   Limits: 1 <= nums.length <= 3 * 10^4
#           -100 <= nums[i] <= 100
#           nums is sorted
#
# Keywords -> what to loop:
#   "in place"  -> one pointer (j) reads each value, and one pointer (i)
#                  writes the values that I keep.
#   "sorted"    -> a duplicate is always next to its copy.

# 26. Remove Duplicates from Sorted Array: Python version of 0026-remove-duplicates-from-sorted-array.java (same approach)
from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 0  # index of the last unique value kept
        j = 0  # reads every value
        while j < len(nums):
            if nums[i] == nums[j]:
                j = j + 1
            else:
                # move first, then write: nums[i] is already taken
                i = i + 1
                nums[i] = nums[j]
        return i + 1


if __name__ == "__main__":
    s = Solution()
    nums = [1, 1, 2]
    assert s.removeDuplicates(nums) == 2 and nums[:2] == [1, 2]
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    assert s.removeDuplicates(nums) == 5 and nums[:5] == [0, 1, 2, 3, 4]
    # no duplicates: nums[i] = nums[j] copies a value onto itself
    nums = [1, 2, 3]
    assert s.removeDuplicates(nums) == 3 and nums == [1, 2, 3]
    nums = [7]
    assert s.removeDuplicates(nums) == 1 and nums == [7]
    print("26 Remove Duplicates from Sorted Array: all tests passed")
