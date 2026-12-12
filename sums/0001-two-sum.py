# 1. Two Sum: Python version of 0001-two-sum.java (same approach)
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = [0] * 2
        for i in range(len(nums)):
            found = False
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    # the answer is the indices, not the values
                    result[0] = i
                    result[1] = j
                    found = True
                    break
            if found:
                break
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    # indices, not values
    assert s.twoSum([5, 1, 9], 10) == [1, 2]
    print("1 Two Sum: all tests passed")
