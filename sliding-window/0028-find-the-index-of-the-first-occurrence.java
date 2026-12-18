/*
 * 28. Find the Index of the First Occurrence in a String (Easy)
 * https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
 *
 * Problem (in my words):
 *   I get two strings, haystack and needle. I return the first index where
 *   needle starts in haystack, or -1.
 *   Example: "sadbutsad", "sad" -> 0
 *   Example: "leetcode", "leeto" -> -1
 *   Limits: 1 <= haystack.length, needle.length <= 10^4
 *           lowercase letters
 *
 * Keywords -> what to loop:
 *   "first occurrence"  -> I try each start where the needle fits: n - m + 1
 *                          starts. I stop at the first match.
 */

class Solution {
    public int strStr(String haystack, String needle) {
        int needleLen = needle.length();
        int haystackLen = haystack.length();
        for (int i = 0; (i + needleLen) <= haystackLen; i++) {
            int j = 0;
            for (j = 0; j < needleLen; j++) {
                char cn = needle.charAt(j);
                char ch = haystack.charAt(i + j);

                if (cn != ch) {
                    break;
                }
            }
            if (j == needleLen) {
                return i;
            }
        }
        return -1;
    }
}
