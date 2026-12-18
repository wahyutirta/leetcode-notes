/*
 * 27. Remove Element (Easy)
 * https://leetcode.com/problems/remove-element/
 *
 * Problem (in my words):
 *   I get an array nums and a value val. In place, I move all values that
 *   are not val to the start of nums. I return k, the number of these
 *   values. The order can change.
 *   Example: [3,2,2,3], val = 3 -> 2, nums starts with [2,2]
 *   Example: [0,1,2,2,3,0,4,2], val = 2 -> 5, nums starts with 0,1,4,0,3 (any order)
 *   Limits: 0 <= nums.length <= 100
 *           0 <= nums[i] <= 50
 *           0 <= val <= 100
 *
 * Keywords -> what to loop:
 *   "in place", "remove"  -> one pointer reads each value, and one pointer writes
 *                            the values that I keep.
 */

class Solution {
    public int removeElement(int[] nums, int val) {
        int i = 0; // next slot to fill
        int j = 0; // looks for the next value to keep
        while (j < nums.length && i < nums.length) {
            if (nums[i] == val) {
                if (nums[j] == val) {
                    j = j + 1;
                } else {
                    // swap the kept value into slot i
                    nums[i] = nums[j];
                    nums[j] = val;
                    i = i + 1;
                }
            } else {
                if (i == j) {
                    j = j + 1;
                }
                i = i + 1;
            }
        }
        return i;
    }
}
