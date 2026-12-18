/*
 * 242. Valid Anagram (Easy)
 * https://leetcode.com/problems/valid-anagram/
 *
 * Problem (in my words):
 *   I get two strings s and t. I return true if t has the same letters as s,
 *   the same number of times.
 *   Example: "anagram", "nagaram" -> true
 *   Example: "rat", "car" -> false
 *   Limits: 1 <= s.length, t.length <= 5 * 10^4
 *           lowercase letters
 *
 * Keywords -> what to loop:
 *   "anagram"       -> I read each character one time, and I count the letters.
 *   "same letters"  -> I compare the two counts.
 */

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
