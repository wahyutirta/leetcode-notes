/*
 * 4. Median of Two Sorted Arrays (Hard)
 * https://leetcode.com/problems/median-of-two-sorted-arrays/
 *
 * Problem (in my words):
 *   I get two sorted arrays. I return the median of all their numbers
 *   together: the middle number, or the average of the two middle numbers.
 *   Example: nums1 = [1,3], nums2 = [2] -> 2.0
 *   Example: nums1 = [1,2], nums2 = [3,4] -> 2.5
 *   Limits: 0 <= m, n <= 1000, 1 <= m + n <= 2000
 *           -10^6 <= each value <= 10^6
 *           LeetCode asks for O(log(m + n))
 *
 * Keywords -> what to loop:
 *   "two sorted arrays"  -> a merge walk: one pointer for each array.
 *   "median"             -> I walk only to the middle: (m + n) / 2 + 1 steps.
 */

class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        int lengthMerged = nums1.length + nums2.length;
        boolean isEven = (lengthMerged % 2) == 0;

        int nums1Pos = 0;
        int nums2Pos = 0;

        // the last two values picked in merged order
        int prev = 0;
        int curr = 0;

        for (int i = 0; i <= lengthMerged / 2; i++) {
            if (nums2Pos < nums2.length && nums1Pos < nums1.length) {
                if (nums1[nums1Pos] <= nums2[nums2Pos]) {
                    prev = curr;
                    curr = nums1[nums1Pos];
                    nums1Pos++;
                } else {
                    prev = curr;
                    curr = nums2[nums2Pos];
                    nums2Pos++;
                }
            } else if (nums1Pos < nums1.length) {
                prev = curr;
                curr = nums1[nums1Pos];
                nums1Pos++;
            } else if (nums2Pos < nums2.length) {
                prev = curr;
                curr = nums2[nums2Pos];
                nums2Pos++;
            }
        }
        return isEven ? ((double) (prev + curr)) / 2 : (double) curr;
    }
}
