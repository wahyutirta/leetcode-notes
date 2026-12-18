# 15. 3Sum (Medium)
# https://leetcode.com/problems/3sum/
#
# Problem (in my words):
#   I get an array nums. I return all sets of three numbers (at three
#   different indices) with the sum 0. The result must not have the same
#   set two times.
#   Example: [-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]
#   Example: [0,1,1] -> []
#   Example: [0,0,0] -> [[0,0,0]]
#   Limits: 3 <= nums.length <= 3000
#           -10^5 <= nums[i] <= 10^5
#
# Keywords -> what to loop:
#   "sum of 3 numbers"   -> I sort. I hold 1 number. Then two pointers walk toward
#                           each other until they meet.
#   "no duplicate sets"  -> I skip a value that is the same as the value before it.

# 15. 3Sum: Python version of 0015-3sum.java (same approach)
from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            j = i + 1
            k = len(nums) - 1

            while j < k:
                val_i = nums[i]
                val_j = nums[j]
                val_k = nums[k]
                res = val_i + val_j + val_k
                if res == 0:
                    array_res = []
                    array_res.append(val_i)
                    array_res.append(val_j)
                    array_res.append(val_k)
                    result.append(array_res)
                    j = j + 1
                    k = k - 1
                    # skip the same value for j, so the pair changes
                    while j < k and nums[j] == nums[j - 1]:
                        j = j + 1
                elif res > 0:
                    k = k - 1
                else:
                    j = j + 1
        return result


if __name__ == "__main__":
    s = Solution()

    def same(a, b):
        return sorted(sorted(t) for t in a) == sorted(sorted(t) for t in b)

    assert same(s.threeSum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])
    assert same(s.threeSum([0, 1, 1]), [])
    assert same(s.threeSum([0, 0, 0]), [[0, 0, 0]])
    # duplicates: j must skip the same value after a match
    assert same(s.threeSum([-2, 0, 0, 2, 2]), [[-2, 0, 2]])
    assert same(s.threeSum([0, 0, 0, 0]), [[0, 0, 0]])
    print("15 3Sum: all tests passed")
