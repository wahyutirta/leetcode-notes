# 496. Next Greater Element I (Easy)
# https://leetcode.com/problems/next-greater-element-i/
#
# Problem (in my words):
#   I get two arrays of different numbers. nums1 is a subset of nums2. For
#   each number in nums1, I find it in nums2, and I return the first greater
#   number to its right in nums2. If there is none, I return -1. The answers
#   are in the order of nums1.
#   Example: nums1 = [4,1,2], nums2 = [1,3,4,2] -> [-1,3,-1]
#   Example: nums1 = [2,4], nums2 = [1,2,3,4] -> [3,-1]
#   Limits: 1 <= nums1.length <= nums2.length <= 1000
#           0 <= nums1[i], nums2[i] <= 10^4
#           all numbers are different, and each number of nums1 is in nums2
#           LeetCode asks for O(nums1.length + nums2.length)
#
# Keywords -> what to loop:
#   "next greater", "first greater to its right"  -> a stack of the numbers that still wait,
#                                                    one pass over nums2.
#   "subset", "all numbers are different"         -> a map: value -> next greater. nums1 only
#                                                    reads the map.
#   "first", not "biggest"                        -> the biggest number so far is a different question.

# 496. Next Greater Element I: Python version of 0496-next-greater-element-i.java (same approach)
from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # value of nums2 -> the first greater number to its right
        nums_greater_map = {}
        result = [-1] * len(nums1)

        # the values of nums2 that still wait for a greater number.
        # All values are different, so the stack can hold values, not indices.
        s = []
        for current_val in nums2:
            # the current value answers each smaller value on top of the stack
            while s and current_val > s[-1]:
                nums_greater_map[s.pop()] = current_val
            s.append(current_val)

        # a value that never popped is not in the map: -1
        for i, curr_val in enumerate(nums1):
            result[i] = nums_greater_map.get(curr_val, -1)
        return result


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert s.nextGreaterElement([2, 4], [1, 2, 3, 4]) == [3, -1]
    # the first greater, not the biggest: 1 -> 3, not 4
    assert s.nextGreaterElement([1, 3], [1, 3, 2, 4]) == [3, 4]
    # smaller each step: no answers
    assert s.nextGreaterElement([5, 4, 3], [5, 4, 3]) == [-1, -1, -1]
    # 0 is a normal value
    assert s.nextGreaterElement([0], [0, 1]) == [1]
    print("496 Next Greater Element I: all tests passed")
