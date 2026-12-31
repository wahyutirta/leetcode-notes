/*
 * 238. Product of Array Except Self (Medium)
 * https://leetcode.com/problems/product-of-array-except-self/
 *
 * Problem (in my words):
 *   I get an array nums. For each index i, I return the product of all the
 *   numbers except nums[i]. I cannot use division, and the time must be
 *   O(n).
 *   Example: [1,2,3,4] -> [24,12,8,6]
 *   Example: [-1,1,0,-3,3] -> [0,0,9,0,0]
 *   Limits: 2 <= nums.length <= 10^5
 *           -30 <= nums[i] <= 30
 *           each answer fits in a 32-bit int
 *           LeetCode asks for O(n) and no division
 *
 * Keywords -> what to loop:
 *   "except self"       -> the product before i times the product after i.
 *                          Neither one includes nums[i].
 *   "without division"  -> a 0 breaks a division. Before and after need no
 *                          special case for 0.
 *   "O(n)"              -> two passes: left to right for the product before,
 *                          right to left for the product after.
 */

class Solution {
    public int[] productExceptSelf(int[] nums) {
        int[] beforePoint = new int[nums.length];
        int[] result = new int[nums.length];

        // the product before i, without nums[i]. Start at 1: nothing is before index 0.
        for (int i = 0; i < nums.length; i++) {
            if (i == 0) {
                beforePoint[i] = 1;
                // continue;
            } else {
                beforePoint[i] = beforePoint[i - 1] * nums[i - 1];
            }
        }
        // System.out.printf("%s\n", Arrays.toString(beforePoint));

        // right to left: first use the product after i, then multiply nums[i] into it for i - 1
        int rightMultiply = 1;
        for (int i = nums.length - 1; i >= 0; i--) {
            if (i == nums.length - 1) {
                // the last index: there are no numbers after it, so the product after i is 1.
                // The result is only the product before i, without nums[i].
                result[i] = beforePoint[i];
                rightMultiply = rightMultiply * nums[i];
            } else {
                result[i] = beforePoint[i] * rightMultiply;
                rightMultiply = rightMultiply * nums[i];
            }
        }
        // System.out.printf("%s\n", Arrays.toString(result));
        return result;
    }
}
