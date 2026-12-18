/*
 * 3. Longest Substring Without Repeating Characters (Medium)
 * https://leetcode.com/problems/longest-substring-without-repeating-characters/
 *
 * Problem (in my words):
 *   I get a string s. I return the length of the longest substring that has
 *   no character two times. A substring is a part of s without gaps.
 *   Example: "abcabcbb" -> 3   ("abc")
 *   Example: "bbbbb" -> 1   ("b")
 *   Example: "pwwkew" -> 3   ("wke")
 *   Limits: 0 <= s.length <= 5 * 10^4
 *           letters, digits, symbols and spaces
 *
 * Keywords -> what to loop:
 *   "longest substring"  -> a sliding window: right walks to the end of s.
 *   "without repeating"  -> left moves forward only when the window has a
 *                           repeated character.
 */

import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        Set<String> stringSet = new HashSet<>();
        int left = 0;
        int right = left;
        int longest = 0;

        while (right < s.length()) {
            String currentChar = String.valueOf(s.charAt(right));
            if (stringSet.contains(currentChar)) {
                // duplicate: shrink from the left, right stays
                stringSet.remove(String.valueOf(s.charAt(left)));
                left = left + 1;
            } else {
                // new character: grow to the right
                stringSet.add(currentChar);
                right = right + 1;
            }
            int joined = (String.join("", stringSet)).length();

            if (longest < joined) {
                longest = joined;
            }
        }

        return longest;
    }
}
