/*
 * 347. Top K Frequent Elements (Medium)
 * https://leetcode.com/problems/top-k-frequent-elements/
 *
 * Problem (in my words):
 *   I get an array nums and a number k. I return the k numbers that occur
 *   most often, in any order. Only one answer exists.
 *   Example: [1,1,1,2,2,3], k = 2 -> [1,2]
 *   Example: [1], k = 1 -> [1]
 *   Limits: 1 <= nums.length <= 10^5
 *           -10^4 <= nums[i] <= 10^4
 *           k is from 1 to the number of different values
 *           LeetCode asks for better than O(n log n)
 *
 * Keywords -> what to loop:
 *   "frequent"  -> I count each number one time.
 *   "top k"     -> a min-heap with a maximum of k numbers.
 */

import java.util.*;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        int[] resultArray = new int[k];
        Map<Integer, Integer> countMap = new HashMap<>();
        // max-heap by count: the highest count is at the top
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(
            (a, b) -> Integer.compare(countMap.get(b), countMap.get(a))
        );
        for (int i : nums) {
            Integer count = countMap.get(i);
            if (count == null) {
                countMap.put(i, 1);
            } else {
                countMap.put(i, count+1);
            }
        }

        for (int i : countMap.keySet()) {
            maxHeap.add(i);
        }

        for (int i = 0; i < resultArray.length; i++) {
            resultArray[i] = maxHeap.poll();
        }
        return resultArray;
    }
}
