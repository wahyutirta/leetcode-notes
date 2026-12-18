/*
 * 49. Group Anagrams (Medium)
 * https://leetcode.com/problems/group-anagrams/
 *
 * Problem (in my words):
 *   I get an array of words. I put the anagrams in groups, and I return the
 *   groups in any order. Anagrams have the same letters, the same number of
 *   times.
 *   Example: ["eat","tea","tan","ate","nat","bat"] -> [["bat"],["nat","tan"],["ate","eat","tea"]]
 *   Example: [""] -> [[""]]
 *   Example: ["a"] -> [["a"]]
 *   Limits: 1 <= strs.length <= 10^4
 *           0 <= strs[i].length <= 100
 *           lowercase letters
 *
 * Keywords -> what to loop:
 *   "group"    -> I look at each word one time.
 *   "anagram"  -> a key (the sorted letters) in a map.
 */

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
