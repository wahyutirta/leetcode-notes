/*
 * 303. Range Sum Query - Immutable (Easy)
 * https://leetcode.com/problems/range-sum-query-immutable/
 *
 * Problem (in my words):
 *   I make a class that gets an array nums. The array never changes. Then
 *   sumRange(left, right) is called many times. Each call returns the sum
 *   of nums[left] to nums[right], with the two ends included.
 *   Example: NumArray([-2,0,3,-5,2,-1]), sumRange(0,2) -> 1, sumRange(2,5) -> -1,
 *            sumRange(0,5) -> -3
 *   Limits: 1 <= nums.length <= 10^4
 *           -10^5 <= nums[i] <= 10^5
 *           0 <= left <= right < nums.length
 *           a maximum of 10^4 calls to sumRange
 *
 * Keywords -> what to loop:
 *   "Immutable"                        -> the array never changes, so I do the work one time,
 *                                         in the constructor.
 *   "sum of a range"                   -> prefix sums: one loop over nums in the constructor,
 *                                         and no loop in sumRange.
 *   10^4 calls, 10^4 numbers (limits)  -> a loop in each call is about 10^8 steps: too slow.
 */

class NumArray {
    // slot 0 is [0, 0]: the sum of no numbers. Slot i + 1 is [nums[i], the sum of nums[0..i]].
    List<List<Integer>> storage;
    static final int ITEM_POS = 0;
    static final int SUM_POS = 1;

    public NumArray(int[] nums) {
        storage = new ArrayList<>();

        List<Integer> row = new ArrayList<>();
        row.add(0);
        row.add(0);
        storage.add(row);

        for (int i = 0; i < nums.length; i++) {
            row = new ArrayList<>();
            row.add(nums[i]);

            // the sum before nums[i] is in slot i
            List<Integer> prevRow = storage.get(i);
            row.add(nums[i] + prevRow.get(SUM_POS).intValue());

            storage.add(row);
        }
    }

    public int sumRange(int left, int right) {

        // the sum before left is in slot left. The sum up to right is in slot right + 1.
        List<Integer> leftRow = storage.get(left);
        List<Integer> rightRow = storage.get(right+1);

        return rightRow.get(SUM_POS) - leftRow.get(SUM_POS);
    }
}

/**
 * Your NumArray object will be instantiated and called as such:
 * NumArray obj = new NumArray(nums);
 * int param_1 = obj.sumRange(left,right);
 */
