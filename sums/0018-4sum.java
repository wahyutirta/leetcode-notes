/*
 * 18. 4Sum (Medium)
 * https://leetcode.com/problems/4sum/
 *
 * Problem (in my words):
 *   I get an array nums and a number target. I return all sets of four
 *   numbers (at four different indices) with the sum target. The result must
 *   not have the same set two times.
 *   Example: [1,0,-1,0,-2,2], target = 0 -> [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
 *   Example: [2,2,2,2,2], target = 8 -> [[2,2,2,2]]
 *   Limits: 1 <= nums.length <= 200
 *           -10^9 <= nums[i] <= 10^9, -10^9 <= target <= 10^9
 *
 * Keywords -> what to loop:
 *   "sum of 4 numbers"    -> I sort. I hold 2 numbers. Then two pointers walk until
 *                            they meet.
 *   "10^9" in the limits  -> the sum of 4 numbers can be too large for an int:
 *                            use long.
 */

import java.util.*;

class Solution {
    public List<List<Integer>> fourSum(int[] nums, int target) {
        Arrays.sort(nums);
        List<List<Integer>> resultList = new ArrayList<>();

        // for loops: continue still runs i++ / j++
        for (int i = 0; i <= nums.length - 4; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) {
                continue;
            }
            for (int j = i + 1; j <= nums.length - 3; j++) {
                if (j > (i + 1) && nums[j] == nums[j - 1]) {
                    continue;
                }

                int k = j + 1;
                int l = nums.length - 1;

                while (k < l) {
                    // long: four values up to 10^9 do not fit in an int
                    long result = (long) nums[i] + (long) nums[j] + (long) nums[k] + (long) nums[l];
                    long spread = result - ((long) target);

                    if (spread == 0) {
                        resultList.add(List.of(nums[i], nums[j], nums[k], nums[l]));
                        k = k + 1;
                        l = l - 1;
                        while (k < l && nums[k] == nums[k - 1]) {
                            k = k + 1;
                        }
                    } else if (spread > 0) {
                        l = l - 1;
                    } else {
                        k = k + 1;
                    }
                }
            }
        }

        return resultList;
    }
}
