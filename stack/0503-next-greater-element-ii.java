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
