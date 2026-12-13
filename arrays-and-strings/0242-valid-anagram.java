import java.util.*;

class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> mapString = new HashMap<>();

        // +1 for each character of s, -1 for each character of t: an anagram cancels to 0
        editMap(s, mapString, 1);
        editMap(t, mapString, -1);

        return isCancel(mapString);
    }

    public void editMap(String inputS, HashMap<Character, Integer> alphaNum, int val) {
        for (char c : inputS.toCharArray()) {
            if (alphaNum.get(c) == null) {
                alphaNum.put(c, val);
            } else {
                alphaNum.put(c, alphaNum.get(c) + val);
            }

        }
        return;
    }

    public boolean isCancel(HashMap<Character, Integer> mapString) {

        for (Integer val : mapString.values()) {
            if (val.intValue() != 0) {
                return false;
            }
        }

        return true;
    }
}
