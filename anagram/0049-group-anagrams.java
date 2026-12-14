import java.util.*;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> anagramMap = new HashMap<>();
        for (String s : strs) {
            fillAnagramMap(anagramMap, s);
        }
        return new ArrayList<>(anagramMap.values());
    }

    // the key: the sorted letters. All anagrams of a word give the same key.
    public String getKeyAnagram(String s) {
        char[] chars = s.toCharArray();
        Arrays.sort(chars);
        return new String(chars);
    }

    public void fillAnagramMap(Map<String, List<String>> anagramMap, String inputS) {
        String anagramKey = getKeyAnagram(inputS);

        List<String> val = anagramMap.get(anagramKey);
        if (val == null) {
            val = new ArrayList<>(List.of(inputS));
            anagramMap.put(anagramKey, val);
        } else {
            val.add(inputS);
        }

    }
}
