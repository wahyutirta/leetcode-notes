# 18. 4Sum (Medium)
# https://leetcode.com/problems/4sum/
#
# Problem (in my words):
#   I get an array nums and a number target. I return all sets of four
#   numbers (at four different indices) with the sum target. The result must
#   not have the same set two times.
#   Example: [1,0,-1,0,-2,2], target = 0 -> [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
#   Example: [2,2,2,2,2], target = 8 -> [[2,2,2,2]]
#   Limits: 1 <= nums.length <= 200
#           -10^9 <= nums[i] <= 10^9, -10^9 <= target <= 10^9
#
# Keywords -> what to loop:
#   "sum of 4 numbers"    -> I sort. I hold 2 numbers. Then two pointers walk until
#                            they meet.
#   "10^9" in the limits  -> the sum of 4 numbers can be too large for an int:
#                            use long.

# 18. 4Sum: Python version of 0018-4sum.java (same approach)
from typing import List


class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result_list = []

        # for loops: continue still goes to the next i / j
        for i in range(len(nums) - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, len(nums) - 2):
                if j > (i + 1) and nums[j] == nums[j - 1]:
                    continue

                k = j + 1
                l = len(nums) - 1

                while k < l:
                    # Java needs long: four values up to 10^9 do not fit in an int.
                    # Python ints never overflow.
                    result = nums[i] + nums[j] + nums[k] + nums[l]
                    spread = result - target

                    if spread == 0:
                        result_list.append([nums[i], nums[j], nums[k], nums[l]])
                        k = k + 1
                        l = l - 1
                        while k < l and nums[k] == nums[k - 1]:
                            k = k + 1
                    elif spread > 0:
                        l = l - 1
                    else:
                        k = k + 1

        return result_list


if __name__ == "__main__":
    s = Solution()

    def same(a, b):
        return sorted(sorted(t) for t in a) == sorted(sorted(t) for t in b)

    assert same(s.fourSum([1, 0, -1, 0, -2, 2], 0),
                [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
    assert same(s.fourSum([2, 2, 2, 2, 2], 8), [[2, 2, 2, 2]])
    # loop limits: must still run for exactly 4 numbers
    assert same(s.fourSum([0, 0, 0, 0], 0), [[0, 0, 0, 0]])
    # overflow trap in Java: 4 * 10^9 must not wrap around to the target
    assert same(s.fourSum([1000000000] * 4, -294967296), [])
    # no early stop: negative numbers can still reach the target
    assert same(s.fourSum([-5, -4, 1, 10], 2), [[-5, -4, 1, 10]])
    print("18 4Sum: all tests passed")
