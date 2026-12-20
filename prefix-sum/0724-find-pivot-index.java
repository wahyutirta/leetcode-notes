/*
 * 724. Find Pivot Index (Easy)
 * https://leetcode.com/problems/find-pivot-index/
 *
 * Problem (in my words):
 *   I get an array nums. A pivot index is an index where the sum of all
 *   numbers to its left equals the sum of all numbers to its right. The
 *   number at the pivot is in neither sum. At an edge, the empty side has
 *   the sum 0. I return the leftmost pivot index, or -1.
 *   Example: [1,7,3,6,5,6] -> 3   (1 + 7 + 3 = 11 = 5 + 6)
 *   Example: [1,2,3] -> -1
 *   Example: [2,1,-1] -> 0   (left: nothing = 0, right: 1 + (-1) = 0)
 *   Limits: 1 <= nums.length <= 10^4
 *           -1000 <= nums[i] <= 1000
 *
 * Keywords -> what to loop:
 *   "sum to the left", "sum to the right"  -> two sums: the sum before i and the sum after i.
 *                                             Neither includes nums[i].
 *   "leftmost"                             -> I check from left to right and stop at the first match.
 */

class Solution {
    public int pivotIndex(int[] nums) {
        // each row: [nums[i], the sum after i, the sum before i]. The two sums do not include nums[i].
        int itemPos = 0;
        int leftToRightPos = 2;
        int rightToLeftPos = 1;
        List<List<Integer>> arrayNums = new ArrayList<>();
        List<Integer> row;

        for (int i = 0; i <= nums.length; i++) {
            row = new ArrayList<>();
            row.add(0);
            row.add(0);
            row.add(0);
            arrayNums.add(row);
        }

        // right to left: the sum after i = the sum after i + 1 + nums[i + 1]
        for (int i = nums.length - 1; i >= 0; i--) {
            row = arrayNums.get(i);
            if (i == nums.length - 1) {
                row.set(itemPos, nums[i]);
                row.set(rightToLeftPos, 0);
            } else {
                row.set(itemPos, nums[i]);

                List<Integer> prevRow = arrayNums.get(i + 1);
                int val = prevRow.get(rightToLeftPos).intValue() + prevRow.get(itemPos).intValue();
                row.set(rightToLeftPos, val);
            }

        }

        // left to right: the sum before i = the sum before i - 1 + nums[i - 1].
        // The check is in this loop, so the first match is the leftmost pivot.
        for (int i = 0; i < nums.length; i++) {
            row = arrayNums.get(i);
            if (i == 0) {
                row.set(leftToRightPos, 0);
            } else {

                List<Integer> prevRow = arrayNums.get(i - 1);
                int val = prevRow.get(leftToRightPos).intValue() + prevRow.get(itemPos).intValue();
                row.set(leftToRightPos, val);
            }

            // System.out.printf("%s\n", row.toString());
            if (row.get(1).equals(row.get(2)))
            {
                return i;
            }

        }

        return -1;
    }
}
