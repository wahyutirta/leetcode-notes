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
