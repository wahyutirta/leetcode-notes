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
