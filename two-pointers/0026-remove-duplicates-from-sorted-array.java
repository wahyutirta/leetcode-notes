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
