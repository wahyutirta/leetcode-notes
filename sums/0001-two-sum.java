/*
 * 1. Two Sum (Easy)
 * https://leetcode.com/problems/two-sum/
 *
 * Problem (in my words):
 *   I get an array nums and a number target. Exactly two numbers in nums
 *   add up to target. I return their two indices. I cannot use the same
 *   index two times.
 *   Example: nums = [2,7,11,15], target = 9 -> [0,1]
 *   Example: nums = [3,2,4], target = 6 -> [1,2]
 *   Example: nums = [3,3], target = 6 -> [0,1]
 *   Limits: 2 <= nums.length <= 10^4
 *           -10^9 <= nums[i] <= 10^9, -10^9 <= target <= 10^9
 *           exactly one answer exists
 *
 * Keywords -> what to loop:
 *   "two numbers", "add up to target"  -> I look at each number one time, and I ask a map
 *                                         for target - nums[i]. (My code: all pairs.)
 *   "return the indices"               -> do not sort: a sort moves the indices.
 */

class Solution {
    public int[] twoSum(int[] nums, int target) {
        int[] result = new int[2];
        for (int i = 0; i < nums.length; i++) {
            boolean found = false;
            for (int j = i + 1; j < nums.length; j++) {
                if (nums[i] + nums[j] == target) {
                    // the answer is the indices, not the values
                    result[0] = i;
                    result[1] = j;
                    found = true;
                    break;
                }
            }
            if (found) {
                break;
            }
        }
        return result;
    }
}
