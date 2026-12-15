import java.util.*;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        int[] resultArray = new int[k];
        List<List<Integer>> bucketNums = new ArrayList<>();
        Map<Integer, Integer> countMap = new HashMap<>();
        // a count is between 1 and n: use it as the index of a bucket
        // 0 will never be filled because we store count
        for (int i = 0; i <= nums.length; i++) {
            bucketNums.add(new ArrayList<>());
        }
        for (int i : nums) {
            Integer count = countMap.get(i);
            if (count == null) {
                countMap.put(i, 1);
            } else {
                countMap.put(i, count+1);
            }
        }
        for (int i : countMap.keySet()) {
            List<Integer> targetRow = bucketNums.get(countMap.get(i));
            targetRow.add(i);
        }
        // read the buckets from the highest count to the lowest
        int kFill = 0;
        int bucketNumsLength = (bucketNums.size() - 1);
        while(kFill < k){
            List<Integer> rows = bucketNums.get(bucketNumsLength);
            if(rows.size() != 0) {
                for (Integer item : rows){
                    resultArray[kFill] = item.intValue();
                    kFill++;
                    if (kFill == k) break;
                }
            }
            bucketNumsLength--;
        }
        return resultArray;
    }
}
