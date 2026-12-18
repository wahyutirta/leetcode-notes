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
 *   "subarray"  -> I try each start i, and each end j after it: about
 *                  n * n / 2 pairs. This is the slow version.
 */

class Solution {
    public int subarraySum(int[] nums, int k) {
        int count = 0;

        // all subarrays: i is the start, j is the end. O(n^2)
        for (int i = 0; i < nums.length; i++) {
            int key = 0;

            for (int j = i; j < nums.length; j++) {
                key = key + nums[j];

                if (k != key) {
                    continue;
                }

                count = count+1;
            }
        }
        return count;
    }
}
