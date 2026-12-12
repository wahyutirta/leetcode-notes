# 16. 3Sum Closest: Python version of 0016-3sum-closest.java (same approach)
from typing import List


class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        # start with a real sum, not Integer.MAX_VALUE (overflow in Java)
        closest = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            j = i + 1
            k = len(nums) - 1

            while k > j:
                num_i = nums[i]
                num_j = nums[j]
                num_k = nums[k]
                num_sum = num_i + num_j + num_k

                spread = target - num_sum
                if abs(spread) < abs(target - closest):
                    closest = num_sum

                if spread == 0:
                    return num_sum
                elif spread < 0:
                    k = k - 1
                else:
                    j = j + 1
        return closest


if __name__ == "__main__":
    s = Solution()
    assert s.threeSumClosest([-1, 2, 1, -4], 1) == 2
    assert s.threeSumClosest([0, 0, 0], 1) == 0
    # return the sum, not the distance
    assert s.threeSumClosest([1, 1, 1, 0], 100) == 3
    assert s.threeSumClosest([1, 2, 3, 4], 6) == 6
    print("16 3Sum Closest: all tests passed")
