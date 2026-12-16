import java.util.*;

class Solution {
    public int subarraySum(int[] nums, int k) {
        Map<Integer, Integer> mapSum = new HashMap<>();
        int count = 0;
        int key = 0;
        // the empty prefix: the balance 0 occurred 1 time
        mapSum.put(0, 1);
        for (int i = 0; i < nums.length; i++) {
            // 1. the balance: the sum from index 0 to i
            key = key + nums[i];

            // 2. look for key - k: each earlier balance with this value starts one subarray
            Integer val = mapSum.get(key - k);

            if (val != null) {
                count = count + val.intValue();
            }

            // 3. store key, after the look-up
            mapSum.put(key, mapSum.getOrDefault(key, 0) + 1);
        }
        return count;
    }
}
