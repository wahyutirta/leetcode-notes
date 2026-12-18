# 35. Search Insert Position (Easy)
# https://leetcode.com/problems/search-insert-position/
#
# Problem (in my words):
#   I get a sorted array of different numbers and a target. I return the
#   index of target. If it is not there, I return the index where it must
#   go to keep the order.
#   Example: [1,3,5,6], target = 5 -> 2
#   Example: [1,3,5,6], target = 2 -> 1
#   Example: [1,3,5,6], target = 7 -> 4
#   Limits: 1 <= nums.length <= 10^4
#           -10^4 <= nums[i], target <= 10^4
#           nums is sorted, and all values are different
#           LeetCode asks for O(log n)
#
# Keywords -> what to loop:
#   "sorted", "O(log n)"  -> binary search.
#   "insert position"     -> I cut the range in half until it is empty. Then low is
#                            the answer.

# 35. Search Insert Position: Python version of 0035-search-insert-position.java (same approach)
from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        return self.find_num(nums, target)

    def find_num(self, nums: List[int], target: int) -> int:
        middle = len(nums) // 2
        position_target = 0
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            if target < nums[0]:
                return 0
            if nums[0] == target:
                return 0
            else:
                return 1
        elif nums[middle - 1] == target:
            return middle - 1
        elif target > nums[middle - 1]:
            slice_ = nums[middle:len(nums)]
            return middle + self.find_num(slice_, target)
        else:
            slice_ = nums[0:middle - 1]
            return self.find_num(slice_, target)


if __name__ == "__main__":
    s = Solution()
    assert s.searchInsert([1, 3, 5, 6], 5) == 2
    assert s.searchInsert([1, 3, 5, 6], 2) == 1
    assert s.searchInsert([1, 3, 5, 6], 7) == 4
    # every target from 0 to 7
    assert [s.searchInsert([1, 3, 5, 6], t) for t in range(8)] == [0, 0, 1, 1, 2, 2, 3, 4]
    assert s.searchInsert([1, 3, 5], 4) == 2
    # going left gives an empty slice
    assert s.searchInsert([1, 3], 0) == 0
    assert s.searchInsert([1], 0) == 0
    assert s.searchInsert([1], 1) == 0
    assert s.searchInsert([1], 2) == 1
    print("35 Search Insert Position: all tests passed")
