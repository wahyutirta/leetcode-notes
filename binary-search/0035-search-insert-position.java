/*
 * 35. Search Insert Position (Easy)
 * https://leetcode.com/problems/search-insert-position/
 *
 * Problem (in my words):
 *   I get a sorted array of different numbers and a target. I return the
 *   index of target. If it is not there, I return the index where it must
 *   go to keep the order.
 *   Example: [1,3,5,6], target = 5 -> 2
 *   Example: [1,3,5,6], target = 2 -> 1
 *   Example: [1,3,5,6], target = 7 -> 4
 *   Limits: 1 <= nums.length <= 10^4
 *           -10^4 <= nums[i], target <= 10^4
 *           nums is sorted, and all values are different
 *           LeetCode asks for O(log n)
 *
 * Keywords -> what to loop:
 *   "sorted", "O(log n)"  -> binary search.
 *   "insert position"     -> I cut the range in half until it is empty. Then low is
 *                            the answer.
 */

import java.util.*;

class Solution {
    public int searchInsert(int[] nums, int target) {
        return findNum(nums, target);
    }

    public int findNum(int[] nums, int target) {
        int middle = nums.length / 2;
        int positionTarget = 0;
        if (nums.length == 0) {
            return 0;
        }
        if (nums.length == 1) {
            if (target < nums[0]) {
                return 0;
            }
            if (nums[0] == target) {
                return 0;
            } else {
                return 1;
            }
        }
        else if (nums[middle - 1] == target) {
            return (middle - 1);
        } else if (target > nums[middle - 1]) {
            int[] slice = Arrays.copyOfRange(nums, middle, nums.length);
            return middle + findNum(slice, target);
        } else {
            int[] slice = Arrays.copyOfRange(nums, 0, middle-1);
            return findNum(slice, target);
        }
    }
}
