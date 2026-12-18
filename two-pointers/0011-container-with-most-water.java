/*
 * 11. Container With Most Water (Medium)
 * https://leetcode.com/problems/container-with-most-water/
 *
 * Problem (in my words):
 *   I get an array height. Each value is a vertical line at its index. Two
 *   lines and the x-axis make a container. I return the largest amount of
 *   water that one container can hold.
 *   Example: [1,8,6,2,5,4,8,3,7] -> 49
 *   Example: [1,1] -> 1
 *   Limits: 2 <= n <= 10^5
 *           0 <= height[i] <= 10^4
 *
 * Keywords -> what to loop:
 *   "two lines"   -> two pointers start at the two ends.
 *   "most water"  -> I move the pointer of the shorter line, until the
 *                    pointers meet.
 */

// Claude's solution, not mine. I only read the proof. Write it again myself later.
class Solution {
    public int maxArea(int[] height) {
        int left = 0;
        int right = height.length - 1;
        int best = 0;

        while (left < right) {
            int width = right - left;
            int water = Math.min(height[left], height[right]) * width;
            best = Math.max(best, water);

            // move the shorter line: each other container with it is narrower and not higher
            if (height[left] < height[right]) {
                left++;
            } else {
                right--;
            }
        }
        return best;
    }
}
