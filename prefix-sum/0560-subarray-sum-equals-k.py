# 560. Subarray Sum Equals K: Python version of 0560-subarray-sum-equals-k.java (same approach)
from typing import Dict, List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        map_sum: Dict[int, int] = {}
        count = 0
        key = 0
        # the empty prefix: the balance 0 occurred 1 time
        map_sum[0] = 1
        for i in range(len(nums)):
            # 1. the balance: the sum from index 0 to i
            key = key + nums[i]

            # 2. look for key - k: each earlier balance with this value starts one subarray
            val = map_sum.get(key - k)

            # "if val:" is also false for 0. Test for a missing key with "is not None".
            if val is not None:
                count = count + val

            # 3. store key, after the look-up
            map_sum[key] = map_sum.get(key, 0) + 1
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
    print("560 Subarray Sum Equals K: all tests passed")
