# 347. Top K Frequent Elements (Medium)
# https://leetcode.com/problems/top-k-frequent-elements/
#
# Problem (in my words):
#   I get an array nums and a number k. I return the k numbers that occur
#   most often, in any order. Only one answer exists.
#   Example: [1,1,1,2,2,3], k = 2 -> [1,2]
#   Example: [1], k = 1 -> [1]
#   Limits: 1 <= nums.length <= 10^5
#           -10^4 <= nums[i] <= 10^4
#           k is from 1 to the number of different values
#           LeetCode asks for better than O(n log n)
#
# Keywords -> what to loop:
#   "frequent"  -> I count each number one time.
#   "top k"     -> buckets by count: I read them from the biggest count
#                  until I have k numbers.

# 347. Top K Frequent Elements: Python version of 0347-top-k-frequent-elements.java (same approach)
from typing import Dict, List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result_array = [0] * k
        bucket_nums: List[List[int]] = []
        count_map: Dict[int, int] = {}
        # a count is between 1 and n: use it as the index of a bucket
        # 0 will never be filled because we store count
        for i in range(len(nums) + 1):
            bucket_nums.append([])
        for i in nums:
            count = count_map.get(i)
            if count is None:
                count_map[i] = 1
            else:
                count_map[i] = count + 1
        for i in count_map.keys():
            target_row = bucket_nums[count_map[i]]
            target_row.append(i)
        # read the buckets from the highest count to the lowest
        k_fill = 0
        bucket_nums_length = len(bucket_nums) - 1
        while k_fill < k:
            rows = bucket_nums[bucket_nums_length]
            if len(rows) != 0:
                for item in rows:
                    result_array[k_fill] = item
                    k_fill += 1
                    if k_fill == k:
                        break
            bucket_nums_length -= 1
        return result_array


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert s.topKFrequent([1], 1) == [1]
    assert sorted(s.topKFrequent([1, 2], 2)) == [1, 2]
    assert sorted(s.topKFrequent([4, 1, -1, 2, -1, 2, 3], 2)) == [-1, 2]
    # two numbers in one bucket: the bucket must be a list
    assert sorted(s.topKFrequent([1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sorted(s.topKFrequent([3, 3, 4, 4, 5, 5, 6, 6, 1], 4)) == [3, 4, 5, 6]
    assert sorted(s.topKFrequent([5, 5, 5, 5], 1)) == [5]
    print("347 Top K Frequent Elements: all tests passed")
