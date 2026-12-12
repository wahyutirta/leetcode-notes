import java.util.*;

class Solution {
    public int searchInsert(int[] nums, int target) {
        return findNum(nums, target);
    }

    public int findNum(int[] nums, int target) {
        int middle = nums.length / 2;
        int positionTarget = 0;
        if (nums.length == 0) {
            return 0;
        }
        if (nums.length == 1) {
            if (target < nums[0]) {
                return 0;
            }
            if (nums[0] == target) {
                return 0;
            } else {
                return 1;
            }
        }
        else if (nums[middle - 1] == target) {
            return (middle - 1);
        } else if (target > nums[middle - 1]) {
            int[] slice = Arrays.copyOfRange(nums, middle, nums.length);
            return middle + findNum(slice, target);
        } else {
            int[] slice = Arrays.copyOfRange(nums, 0, middle-1);
            return findNum(slice, target);
        }
    }
}
