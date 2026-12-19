/*
 * 703. Kth Largest Element in a Stream (Easy)
 * https://leetcode.com/problems/kth-largest-element-in-a-stream/
 *
 * Problem (in my words):
 *   I make a class. It gets a number k and a list of numbers. Then more
 *   numbers come one at a time with add(val). After each add, I return the
 *   k-th largest number of all the numbers so far. Equal numbers count
 *   separately: in [8,7,7], the 2nd and the 3rd largest are both 7.
 *   Example: KthLargest(3, [4,5,8,2]), add(3) -> 4, add(5) -> 5, add(10) -> 5,
 *            add(9) -> 8, add(4) -> 8
 *   Example: KthLargest(4, [7,7,7,7,8,3]), add(2) -> 7, add(10) -> 7, add(9) -> 7,
 *            add(9) -> 8
 *   Limits: 0 <= nums.length <= 10^4
 *           1 <= k <= nums.length + 1
 *           -10^4 <= nums[i], val <= 10^4
 *           a maximum of 10^4 calls to add
 *
 * Keywords -> what to loop:
 *   "k-th largest"                   -> a min-heap that keeps only the k largest numbers.
 *                                       Its top is the answer.
 *   "stream", "add"                  -> design a class: no loop in add. The constructor looks
 *                                       at each number of nums one time.
 *   "k <= nums.length + 1" (limits)  -> after the first add, there are always k numbers:
 *                                       add always has an answer.
 */

class KthLargest {
    // a min-heap with the k largest numbers so far. Its top is the k-th largest.
    PriorityQueue<Integer> storage;
    int maxSize;

    public KthLargest(int k, int[] nums) {
        maxSize = k;
        storage = new PriorityQueue<>(
                (a, b) -> Integer.compare(a, b));

        for (int i = 0; i < nums.length; i++) {
            if (storage.size() != k) {
                storage.add(nums[i]);
            } else {
                // a number that is not bigger than the top can never be the answer
                if (storage.peek() < nums[i]) {
                    storage.poll();
                    storage.add(nums[i]);
                }
            }
        }

    }

    public int add(int val) {
        // this branch assume k = heap size
        if (!storage.isEmpty() && storage.size() == maxSize && storage.peek() < val) {
            storage.poll();
            storage.add(val);
        } else if (storage.isEmpty() || storage.size() < maxSize) {
            // at the start, the heap can have k - 1 numbers
            storage.add(val);
        }

        return storage.peek();
    }
}

/**
 * Your KthLargest object will be instantiated and called as such:
 * KthLargest obj = new KthLargest(k, nums);
 * int param_1 = obj.add(val);
 */
