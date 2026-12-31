/*
 * 523. Continuous Subarray Sum (Medium)
 * https://leetcode.com/problems/continuous-subarray-sum/
 *
 * Problem (in my words):
 *   I get an array nums and a number k. I return true if a subarray with
 *   2 or more numbers has a sum that is a multiple of k. 0 is a multiple
 *   of k.
 *   Example: [23,2,4,6,7], k = 6 -> true (2 + 4 = 6)
 *   Example: [23,2,6,4,7], k = 13 -> false
 *   Limits: 1 <= nums.length <= 10^5
 *           0 <= nums[i] <= 10^9
 *           0 <= sum(nums) <= 2^31 - 1
 *           1 <= k <= 2^31 - 1
 *
 * Keywords -> what to loop:
 *   "subarray", "multiple of k"  -> a running balance. Store balance % k. Two equal
 *                                   remainders: the numbers between add up to a multiple of k.
 *   "at least two elements"      -> the map stores a position: the first index of each
 *                                   remainder. The length is i - first index.
 *   "0 is a multiple of k"       -> a balance that does not change counts. The "nothing"
 *                                   value {0: -1} finds a subarray that starts at index 0.
 */

class Solution {
    public boolean checkSubarraySum(int[] nums, int k) {
        // the remainder of the balance -> the first index where this remainder appeared
        HashMap<Integer, Integer> balanceMap = new HashMap<>();
        int key = 0;
        // the "nothing" value: remainder 0 before index 0. The map stores indices, so it is -1.
        balanceMap.put(0, -1);
        for (int i = 0; i < nums.length; i++) {
            key = key + nums[i];

            int keyModByK = key % k;

            Integer positionPreviousKeyModK = balanceMap.get(keyModByK);

            if (positionPreviousKeyModK != null) {
                // the same remainder again: the numbers after the first index, up to i,
                // add up to a multiple of k
                int distance = i - positionPreviousKeyModK;

                if (distance >= 2) {
                    return true;
                }
            } else {
                // store only the first index: it gives the longest subarray
                balanceMap.put(keyModByK, i);
            }
        }
        return false;
    }
}
