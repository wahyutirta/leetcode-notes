/*
 * 14. Longest Common Prefix (Easy)
 * https://leetcode.com/problems/longest-common-prefix/
 *
 * Problem (in my words):
 *   I get an array of strings. I return the longest start that all strings
 *   share. If there is none, I return "".
 *   Example: ["flower","flow","flight"] -> "fl"
 *   Example: ["dog","racecar","car"] -> ""
 *   Limits: 1 <= strs.length <= 200
 *           0 <= strs[i].length <= 200
 *           lowercase letters
 *
 * Keywords -> what to loop:
 *   "common prefix"  -> the first string is the first prefix. I check each
 *                       string after the first one, and I make the prefix shorter
 *                       until the string starts with it.
 */

class Solution {
    public String longestCommonPrefix(String[] strs) {
        String lPrefix = "";

        for (int i = 0; i < strs.length; i++) {
            boolean isMatch = false;
            while (isMatch != true) {
                String currentString = strs[i];

                if (i == 0) {
                    lPrefix = currentString;
                    isMatch = true;
                } else {
                    // every string starts with "": the loop stops before the prefix gets shorter than ""
                    if (currentString.startsWith(lPrefix)) {
                        isMatch = true;
                    } else {
                        lPrefix = lPrefix.substring(0, (lPrefix.length() - 1));
                    }
                }
            }
        }
        return lPrefix;
    }
}
