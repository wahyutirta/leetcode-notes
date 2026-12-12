class Solution {
    public int removeElement(int[] nums, int val) {
        int i = 0; // next slot to fill
        int j = 0; // looks for the next value to keep
        while (j < nums.length && i < nums.length) {
            if (nums[i] == val) {
                if (nums[j] == val) {
                    j = j + 1;
                } else {
                    // swap the kept value into slot i
                    nums[i] = nums[j];
                    nums[j] = val;
                    i = i + 1;
                }
            } else {
                if (i == j) {
                    j = j + 1;
                }
                i = i + 1;
            }
        }
        return i;
    }
}
