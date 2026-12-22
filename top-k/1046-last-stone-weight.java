/*
 * 1046. Last Stone Weight (Easy)
 * https://leetcode.com/problems/last-stone-weight/
 *
 * Problem (in my words):
 *   I get the weights of some stones. In each turn, I take the two heaviest
 *   stones and smash them together. If the two weights are equal, both
 *   stones are destroyed. If not, the lighter stone is destroyed, and the
 *   heavier stone gets the difference as its new weight. At the end, a
 *   maximum of one stone is left. I return its weight, or 0 if none is left.
 *   Example: [2,7,4,1,8,1] -> 1
 *   Example: [1] -> 1
 *   Limits: 1 <= stones.length <= 30
 *           1 <= stones[i] <= 1000
 *
 * Keywords -> what to loop:
 *   "the two heaviest", each turn  -> a max-heap: poll() two times in each turn.
 *   "a maximum of one stone"       -> while the heap has 2 or more stones. Each turn removes
 *                                     at least one stone, so the loop stops.
 *   "equal: both are destroyed"    -> add the difference only if it is more than 0.
 */

class Solution {

    public int lastStoneWeight(int[] stones) {
        // a max-heap: the heaviest stone is on top
        PriorityQueue<Integer> maxWeightHeap = new PriorityQueue<>(
                (a, b) -> Integer.compare(b, a));

        for (int i = 0; i < stones.length; i++) {
            maxWeightHeap.add(stones[i]);
        }

        // each turn smashes the two heaviest stones
        while (maxWeightHeap.size() >= 2) {
            int firstStone = maxWeightHeap.poll().intValue();

            int secondStone = maxWeightHeap.poll().intValue();

            int whatLeft = Math.abs(firstStone - secondStone);
            // equal stones: both are destroyed, and nothing goes back
            if (whatLeft > 0) {
                maxWeightHeap.add(whatLeft);
            }
        }
        
        return maxWeightHeap.isEmpty() ? 0 : maxWeightHeap.peek().intValue();

    }
}
