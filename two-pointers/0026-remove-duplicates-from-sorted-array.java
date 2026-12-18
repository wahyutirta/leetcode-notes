/*
 * 26. Remove Duplicates from Sorted Array (Easy)
 * https://leetcode.com/problems/remove-duplicates-from-sorted-array/
 *
 * Problem (in my words):
 *   I get a sorted array nums. In place, I keep one copy of each value at
 *   the start of nums, in the same order. I return k, the number of values
 *   that I keep.
 *   Example: [1,1,2] -> 2, nums starts with [1,2]
 *   Example: [0,0,1,1,1,2,2,3,3,4] -> 5, nums starts with [0,1,2,3,4]
 *   Limits: 1 <= nums.length <= 3 * 10^4
 *           -100 <= nums[i] <= 100
 *           nums is sorted
 *
 * Keywords -> what to loop:
 *   "in place"  -> one pointer (j) reads each value, and one pointer (i)
 *                  writes the values that I keep.
 *   "sorted"    -> a duplicate is always next to its copy.
 */

class Solution {
    public int removeDuplicates(int[] nums) {
        int i = 0; // index of the last unique value kept
        int j = 0; // reads every value
        while (j < nums.length) {
            if (nums[i] == nums[j]) {
                j = j + 1;
            } else {
                // move first, then write: nums[i] is already taken
                i = i + 1;
                nums[i] = nums[j];
            }
        }
        return i + 1;
    }
}
