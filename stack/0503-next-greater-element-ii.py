# 503. Next Greater Element II (Medium)
# https://leetcode.com/problems/next-greater-element-ii/
#
# Problem (in my words):
#   The array is circular: after the last item, the first item comes again.
#   For each item, I return the first greater number after it, in this
#   circular order. If there is none, I return -1.
#   Example: [1,2,1] -> [2,-1,2]
#   Example: [1,2,3,4,3] -> [2,3,4,-1,4]
#   Limits: 1 <= nums.length <= 10^4
#           -10^9 <= nums[i] <= 10^9
#
# Keywords -> what to loop:
#   "circular"      -> I walk around the array two times: 2n steps, with i % n.
#   "next greater"  -> a stack of the items that still wait. A while loop pops
#                      until the top is not smaller.

# 503. Next Greater Element II: Python version of 0503-next-greater-element-ii.java (same approach)
from typing import List


class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # "not found" first. The loop writes only the answers that it finds.
        result = [-1] * n
        # the indices of the items that still wait for a greater number
        stack = []

        # two rounds: in round 2, each item sees the items before it
        for i in range(2 * n):
            value = nums[i % n]
            # the current value answers each smaller item on top of the stack
            while stack and nums[stack[-1]] < value:
                result[stack.pop()] = value
            # push only in round 1. Round 2 only answers.
            if i < n:
                stack.append(i)
        return result


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.nextGreaterElements([1, 2, 1]) == [2, -1, 2]
    assert s.nextGreaterElements([1, 2, 3, 4, 3]) == [2, 3, 4, -1, 4]
    # all equal: no greater number
    assert s.nextGreaterElements([1, 1, 1, 1, 1]) == [-1, -1, -1, -1, -1]
    # one item
    assert s.nextGreaterElements([5]) == [-1]
    # the answers come only in round 2
    assert s.nextGreaterElements([5, 4, 3, 2, 1]) == [-1, 5, 5, 5, 5]
    # 0 is a normal value, not "not found"
    assert s.nextGreaterElements([3, -2, 0]) == [-1, 0, 3]
    assert s.nextGreaterElements([2, 1, 2, 4, 3]) == [4, 2, 4, -1, 4]
    print("503 Next Greater Element II: all tests passed")
