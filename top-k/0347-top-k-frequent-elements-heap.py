# 347. Top K Frequent Elements (heap version): Python version of 0347-top-k-frequent-elements-heap.java (same approach)
import heapq
from typing import Dict, List, Tuple


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result_array = [0] * k
        count_map: Dict[int, int] = {}
        # heapq is a min-heap: push (-count, num), so the highest count is at the top
        max_heap: List[Tuple[int, int]] = []
        for i in nums:
            count = count_map.get(i)
            if count is None:
                count_map[i] = 1
            else:
                count_map[i] = count + 1

        for i in count_map.keys():
            heapq.heappush(max_heap, (-count_map[i], i))

        for i in range(len(result_array)):
            result_array[i] = heapq.heappop(max_heap)[1]
        return result_array


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert s.topKFrequent([1], 1) == [1]
    assert sorted(s.topKFrequent([1, 2], 2)) == [1, 2]
    assert sorted(s.topKFrequent([4, 1, -1, 2, -1, 2, 3], 2)) == [-1, 2]
    assert sorted(s.topKFrequent([1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sorted(s.topKFrequent([3, 3, 4, 4, 5, 5, 6, 6, 1], 4)) == [3, 4, 5, 6]
    assert sorted(s.topKFrequent([5, 5, 5, 5], 1)) == [5]
    print("347 Top K Frequent Elements (heap version): all tests passed")
