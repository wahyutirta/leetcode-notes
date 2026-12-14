import java.util.*;

class Solution {
    public boolean isAnagram(String s, String t) {
        return getKeyAnagram(s).equals(getKeyAnagram(t));
    }

    // the key: the 26 letter counts as text, for example "[3, 0, 0, 0, 0, 0, 1, ...]"
    public String getKeyAnagram(String s) {
        int[] chars = new int[26];
        for (char c : s.toCharArray()) {
            chars[c - 'a'] = (int) (chars[c - 'a'] + 1);
        }

        return Arrays.toString(chars);
    }
}
