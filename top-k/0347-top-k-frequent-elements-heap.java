import java.util.*;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        int[] resultArray = new int[k];
        Map<Integer, Integer> countMap = new HashMap<>();
        // max-heap by count: the highest count is at the top
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(
            (a, b) -> Integer.compare(countMap.get(b), countMap.get(a))
        );
        for (int i : nums) {
            Integer count = countMap.get(i);
            if (count == null) {
                countMap.put(i, 1);
            } else {
                countMap.put(i, count+1);
            }
        }

        for (int i : countMap.keySet()) {
            maxHeap.add(i);
        }

        for (int i = 0; i < resultArray.length; i++) {
            resultArray[i] = maxHeap.poll();
        }
        return resultArray;
    }
}
