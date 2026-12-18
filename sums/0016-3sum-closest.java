/*
 * 16. 3Sum Closest (Medium)
 * https://leetcode.com/problems/3sum-closest/
 *
 * Problem (in my words):
 *   I get an array nums and a number target. I choose three numbers at three
 *   different indices. I return the sum that is nearest to target. Only one
 *   answer exists.
 *   Example: [-1,2,1,-4], target = 1 -> 2
 *   Example: [0,0,0], target = 1 -> 0
 *   Limits: 3 <= nums.length <= 500
 *           -1000 <= nums[i] <= 1000
 *           -10^4 <= target <= 10^4
 *
 * Keywords -> what to loop:
 *   "sum of 3 numbers"  -> I sort. I hold 1 number. Then two pointers walk until
 *                          they meet.
 *   "closest"           -> I keep the sum with the smallest distance to target.
 */

import java.util.*;

class Solution {
    public int threeSumClosest(int[] nums, int target) {
        Arrays.sort(nums);
        // start with a real sum, not Integer.MAX_VALUE (overflow)
        int closest = nums[0] + nums[1] + nums[2];
        for (int i = 0; i < (nums.length - 2); i++) {
            if (i > 0 && nums[i] == nums[i - 1]) {
                continue;
            }
            int j = i + 1;
            int k = (nums.length - 1);

            while (k > j) {
                int numI = nums[i];
                int numJ = nums[j];
                int numK = nums[k];
                int numSum = numI + numJ + numK;

                int spread = target - numSum;
                if (Math.abs(spread) < Math.abs(target - closest)) {
                    closest = numSum;
                }

                if (spread == 0) {
                    return numSum;
                } else if (spread < 0) {
                    k = k - 1;
                } else {
                    j = j + 1;
                }
            }
        }
        return closest;
    }
}
