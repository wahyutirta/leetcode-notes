# 4. Median of Two Sorted Arrays (Hard)
# https://leetcode.com/problems/median-of-two-sorted-arrays/
#
# Problem (in my words):
#   I get two sorted arrays. I return the median of all their numbers
#   together: the middle number, or the average of the two middle numbers.
#   Example: nums1 = [1,3], nums2 = [2] -> 2.0
#   Example: nums1 = [1,2], nums2 = [3,4] -> 2.5
#   Limits: 0 <= m, n <= 1000, 1 <= m + n <= 2000
#           -10^6 <= each value <= 10^6
#           LeetCode asks for O(log(m + n))
#
# Keywords -> what to loop:
#   "two sorted arrays"  -> a merge walk: one pointer for each array.
#   "median"             -> I walk only to the middle: (m + n) / 2 + 1 steps.

# 4. Median of Two Sorted Arrays: Python version of 0004-median-of-two-sorted-arrays.java (same approach)
from typing import List


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        length_merged = len(nums1) + len(nums2)
        is_even = (length_merged % 2) == 0

        nums1_pos = 0
        nums2_pos = 0

        # the last two values picked in merged order
        prev = 0
        curr = 0

        for i in range(length_merged // 2 + 1):
            if nums2_pos < len(nums2) and nums1_pos < len(nums1):
                if nums1[nums1_pos] <= nums2[nums2_pos]:
                    prev = curr
                    curr = nums1[nums1_pos]
                    nums1_pos += 1
                else:
                    prev = curr
                    curr = nums2[nums2_pos]
                    nums2_pos += 1
            elif nums1_pos < len(nums1):
                prev = curr
                curr = nums1[nums1_pos]
                nums1_pos += 1
            elif nums2_pos < len(nums2):
                prev = curr
                curr = nums2[nums2_pos]
                nums2_pos += 1
        return (prev + curr) / 2 if is_even else float(curr)


if __name__ == "__main__":
    s = Solution()
    assert s.findMedianSortedArrays([1, 3], [2]) == 2.0
    assert s.findMedianSortedArrays([1, 2], [3, 4]) == 2.5
    # the two middle values come from the same array; a pointer runs past the end
    assert s.findMedianSortedArrays([1, 2], [5, 6, 7, 8]) == 5.5
    # .5 must not be lost
    assert s.findMedianSortedArrays([1], [2]) == 1.5
    assert s.findMedianSortedArrays([], [1]) == 1.0
    assert s.findMedianSortedArrays([2], []) == 2.0
    assert s.findMedianSortedArrays([1, 2, 3], [4, 5]) == 3.0
    print("4 Median of Two Sorted Arrays: all tests passed")
