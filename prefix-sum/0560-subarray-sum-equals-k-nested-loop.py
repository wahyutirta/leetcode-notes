# 560. Subarray Sum Equals K (Medium)
# https://leetcode.com/problems/subarray-sum-equals-k/
#
# Problem (in my words):
#   I get an array nums and a number k. I return the number of subarrays
#   with the sum k. A subarray is a part of nums without gaps, with at least
#   one item.
#   Example: [1,1,1], k = 2 -> 2
#   Example: [1,2,3], k = 3 -> 2
#   Limits: 1 <= nums.length <= 2 * 10^4
#           -1000 <= nums[i] <= 1000
#           -10^7 <= k <= 10^7
#
# Keywords -> what to loop:
#   "subarray"  -> I try each start i, and each end j after it: about
#                  n * n / 2 pairs. This is the slow version.

# 560. Subarray Sum Equals K (nested loop): Python version of 0560-subarray-sum-equals-k-nested-loop.java (same approach)
from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0

        # all subarrays: i is the start, j is the end. O(n^2)
        for i in range(len(nums)):
            key = 0

            for j in range(i, len(nums)):
                key = key + nums[j]

                if k != key:
                    continue

                count = count + 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.subarraySum([1, 1, 1], 2) == 2
    assert s.subarraySum([1, 2, 3], 3) == 2
    # negative numbers: a sliding window does not work
    assert s.subarraySum([1, -1, 1], 1) == 3
    # the same balance two times: the value counts both
    assert s.subarraySum([3, 1, -1, 2, 1], 3) == 4
    # a subarray in the middle
    assert s.subarraySum([5, 1, 1, 1, 5], 3) == 1
    assert s.subarraySum([1, 2, 1, 2], 3) == 3
    assert s.subarraySum([2, 1, 2], 3) == 2
    # zeros and k = 0
    assert s.subarraySum([0, 0], 0) == 3
    assert s.subarraySum([1], 0) == 0
    assert s.subarraySum([-1, -1, 1], 0) == 1
    assert s.subarraySum([1], 1) == 1
    print("560 Subarray Sum Equals K (nested loop): all tests passed")
