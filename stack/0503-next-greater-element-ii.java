/*
 * 503. Next Greater Element II (Medium)
 * https://leetcode.com/problems/next-greater-element-ii/
 *
 * Problem (in my words):
 *   The array is circular: after the last item, the first item comes again.
 *   For each item, I return the first greater number after it, in this
 *   circular order. If there is none, I return -1.
 *   Example: [1,2,1] -> [2,-1,2]
 *   Example: [1,2,3,4,3] -> [2,3,4,-1,4]
 *   Limits: 1 <= nums.length <= 10^4
 *           -10^9 <= nums[i] <= 10^9
 *
 * Keywords -> what to loop:
 *   "circular"      -> I walk around the array two times: 2n steps, with i % n.
 *   "next greater"  -> a stack of the items that still wait. A while loop pops
 *                      until the top is not smaller.
 */

class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int[] result = new int[nums.length];
        // the indices of the items that still wait for a greater number
        Stack<Integer> stackPos = new Stack<>();
        int n = nums.length;
        // "not found" first. The loop writes only the answers that it finds.
        Arrays.fill(result, -1);
        // two rounds: in round 2, each item sees the items before it
        for (int i = 0; i < (2 * n); i++) {

            // the current value answers each smaller item on top of the stack
            while (!stackPos.empty() && nums[stackPos.peek()] < nums[i % n]) {

                int valFromArr = nums[i % n];

                result[stackPos.peek().intValue()] = valFromArr;
                stackPos.pop();

            }
            // push only in round 1. Round 2 only answers.
            if (i < n){
                stackPos.push(i);
            }

        }
        return result;
    }
}
