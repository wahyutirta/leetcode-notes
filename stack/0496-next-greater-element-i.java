/*
 * 496. Next Greater Element I (Easy)
 * https://leetcode.com/problems/next-greater-element-i/
 *
 * Problem (in my words):
 *   I get two arrays of different numbers. nums1 is a subset of nums2. For
 *   each number in nums1, I find it in nums2, and I return the first greater
 *   number to its right in nums2. If there is none, I return -1. The answers
 *   are in the order of nums1.
 *   Example: nums1 = [4,1,2], nums2 = [1,3,4,2] -> [-1,3,-1]
 *   Example: nums1 = [2,4], nums2 = [1,2,3,4] -> [3,-1]
 *   Limits: 1 <= nums1.length <= nums2.length <= 1000
 *           0 <= nums1[i], nums2[i] <= 10^4
 *           all numbers are different, and each number of nums1 is in nums2
 *           LeetCode asks for O(nums1.length + nums2.length)
 *
 * Keywords -> what to loop:
 *   "next greater", "first greater to its right"  -> a stack of the numbers that still wait,
 *                                                    one pass over nums2.
 *   "subset", "all numbers are different"         -> a map: value -> next greater. nums1 only
 *                                                    reads the map.
 *   "first", not "biggest"                        -> the biggest number so far is a different question.
 */

class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        // value of nums2 -> the first greater number to its right
        Map<Integer, Integer> numsGreaterMap = new HashMap<>();

        int[] result = new int[nums1.length];
        Arrays.fill(result, -1);

        // the values of nums2 that still wait for a greater number.
        // All values are different, so the stack can hold values, not indices.
        Stack<Integer> s = new Stack<>();

        for (int i = 0; i < nums2.length; i++) {
            int currentVal = nums2[i];
            // the current value answers each smaller value on top of the stack
            while (!s.empty() && currentVal > s.peek().intValue()) {
                numsGreaterMap.put(s.peek(), currentVal);
                s.pop();
            }

            s.push(currentVal);
        }
        // a value that never popped is not in the map: -1
        for (int i = 0; i < nums1.length; i++) {
            int currVal = nums1[i];
            Integer item = numsGreaterMap.getOrDefault(currVal, -1);

            result[i] = item.intValue();

        }
        return result;
    }
}
