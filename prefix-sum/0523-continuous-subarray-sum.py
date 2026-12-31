# 523. Continuous Subarray Sum (Medium)
# https://leetcode.com/problems/continuous-subarray-sum/
#
# Problem (in my words):
#   I get an array nums and a number k. I return true if a subarray with
#   2 or more numbers has a sum that is a multiple of k. 0 is a multiple
#   of k.
#   Example: [23,2,4,6,7], k = 6 -> true (2 + 4 = 6)
#   Example: [23,2,6,4,7], k = 13 -> false
#   Limits: 1 <= nums.length <= 10^5
#           0 <= nums[i] <= 10^9
#           0 <= sum(nums) <= 2^31 - 1
#           1 <= k <= 2^31 - 1
#
# Keywords -> what to loop:
#   "subarray", "multiple of k"  -> a running balance. Store balance % k. Two equal
#                                   remainders: the numbers between add up to a multiple of k.
#   "at least two elements"      -> the map stores a position: the first index of each
#                                   remainder. The length is i - first index.
#   "0 is a multiple of k"       -> a balance that does not change counts. The "nothing"
#                                   value {0: -1} finds a subarray that starts at index 0.

# 523. Continuous Subarray Sum: Python version of 0523-continuous-subarray-sum.java (same approach)
from typing import List


class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        # the remainder of the balance -> the first index where this remainder appeared.
        # The "nothing" value: remainder 0 before index 0. The map stores indices, so it is -1.
        balance_map = {0: -1}
        key = 0
        for i in range(len(nums)):
            key = key + nums[i]
            key_mod_by_k = key % k
            position_previous = balance_map.get(key_mod_by_k)
            if position_previous is not None:
                # the same remainder again: the numbers after the first index, up to i,
                # add up to a multiple of k
                if i - position_previous >= 2:
                    return True
            else:
                # store only the first index: it gives the longest subarray
                balance_map[key_mod_by_k] = i
        return False


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.checkSubarraySum([23, 2, 4, 6, 7], 6) is True
    assert s.checkSubarraySum([23, 2, 6, 4, 7], 6) is True
    assert s.checkSubarraySum([23, 2, 6, 4, 7], 13) is False
    # a subarray that starts at index 0: needs the "nothing" value {0: -1}
    assert s.checkSubarraySum([2, 4], 6) is True
    assert s.checkSubarraySum([2, 4, 3], 6) is True
    # the balance stays 5: [0, 0] adds up to 0, a multiple of 3. Keep the first index.
    assert s.checkSubarraySum([5, 0, 0, 0], 3) is True
    # keep the first index, not the new one
    assert s.checkSubarraySum([1, 2, 2], 2) is True
    # one number is not enough
    assert s.checkSubarraySum([5], 5) is False
    # 0 is a multiple of k
    assert s.checkSubarraySum([0, 0], 1) is True
    print("523 Continuous Subarray Sum: all tests passed")
