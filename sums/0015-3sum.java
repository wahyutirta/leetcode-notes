/*
 * 15. 3Sum (Medium)
 * https://leetcode.com/problems/3sum/
 *
 * Problem (in my words):
 *   I get an array nums. I return all sets of three numbers (at three
 *   different indices) with the sum 0. The result must not have the same
 *   set two times.
 *   Example: [-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]
 *   Example: [0,1,1] -> []
 *   Example: [0,0,0] -> [[0,0,0]]
 *   Limits: 3 <= nums.length <= 3000
 *           -10^5 <= nums[i] <= 10^5
 *
 * Keywords -> what to loop:
 *   "sum of 3 numbers"   -> I sort. I hold 1 number. Then two pointers walk toward
 *                           each other until they meet.
 *   "no duplicate sets"  -> I skip a value that is the same as the value before it.
 */

import java.util.*;

class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> result = new ArrayList<>();
        for (int i = 0; i < (nums.length - 2); i++) {
            if (i > 0 && nums[i] == nums[i - 1]) {
                continue;
            }
            int j = i + 1;
            int k = (nums.length - 1);

            while (j < k) {
                int valI = nums[i];
                int valJ = nums[j];
                int valK = nums[k];
                int res = valI + valJ + valK;
                if (res == 0) {
                    ArrayList<Integer> arrayRes = new ArrayList<Integer>();
                    arrayRes.add(valI);
                    arrayRes.add(valJ);
                    arrayRes.add(valK);
                    result.add(arrayRes);
                    j = j + 1;
                    k = k - 1;
                    // skip the same value for j, so the pair changes
                    while (j < k && nums[j] == nums[j - 1]) {
                        j = j + 1;
                    }
                } else if (res > 0) {
                    k = k - 1;
                } else {
                    j = j + 1;
                }
            }
        }
        return result;
    }
}
