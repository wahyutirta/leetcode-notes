class Solution {
    public int subarraySum(int[] nums, int k) {
        int count = 0;

        // all subarrays: i is the start, j is the end. O(n^2)
        for (int i = 0; i < nums.length; i++) {
            int key = 0;

            for (int j = i; j < nums.length; j++) {
                key = key + nums[j];

                if (k != key) {
                    continue;
                }

                count = count+1;
            }
        }
        return count;
    }
}
