/*
 * 560. Subarray Sum Equals K (Medium)
 * https://leetcode.com/problems/subarray-sum-equals-k/
 *
 * Problem (in my words):
 *   I get an array nums and a number k. I return the number of subarrays
 *   with the sum k. A subarray is a part of nums without gaps, with at least
 *   one item.
 *   Example: [1,1,1], k = 2 -> 2
 *   Example: [1,2,3], k = 3 -> 2
 *   Limits: 1 <= nums.length <= 2 * 10^4
 *           -1000 <= nums[i] <= 1000
 *           -10^7 <= k <= 10^7
 *
 * Keywords -> what to loop:
 *   "subarray", "sum equals k"  -> I walk the array one time, and I keep a running sum
 *                                  (the balance).
 *   "-1000" in the limits       -> negative numbers: a sliding window does not work. I
 *                                  look for balance - k in a map.
 */

import java.util.*;

class Solution {
    public int subarraySum(int[] nums, int k) {
        Map<Integer, Integer> mapSum = new HashMap<>();
        int count = 0;
        int key = 0;
        // the empty prefix: the balance 0 occurred 1 time
        mapSum.put(0, 1);
        for (int i = 0; i < nums.length; i++) {
            // 1. the balance: the sum from index 0 to i
            key = key + nums[i];

            // 2. look for key - k: each earlier balance with this value starts one subarray
            Integer val = mapSum.get(key - k);

            if (val != null) {
                count = count + val.intValue();
            }

            // 3. store key, after the look-up
            mapSum.put(key, mapSum.getOrDefault(key, 0) + 1);
        }
        return count;
    }
}
