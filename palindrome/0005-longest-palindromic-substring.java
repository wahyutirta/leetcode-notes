/*
 * 5. Longest Palindromic Substring (Medium)
 * https://leetcode.com/problems/longest-palindromic-substring/
 *
 * Problem (in my words):
 *   I get a string s. I return the longest part of s (without gaps) that
 *   reads the same from the left and from the right.
 *   Example: "babad" -> "bab"   ("aba" is also correct)
 *   Example: "cbbd" -> "bb"
 *   Limits: 1 <= s.length <= 1000
 *           digits and English letters
 *
 * Keywords -> what to loop:
 *   "palindromic"        -> each palindrome has a center.
 *   "longest substring"  -> I try each center (i, i) and (i, i + 1), and I go out
 *                           while the two ends are the same.
 */

class Solution {
    public String longestPalindrome(String s) {
        String longest = "";
        for (int i = 0; i < s.length(); i++) {
            String oddPalindrom = getPalindrom(i, i, s);      // center on a character
            String evenPalindrom = getPalindrom(i, i + 1, s); // center between two characters

            String currentLongest = oddPalindrom.length() > evenPalindrom.length() ? oddPalindrom : evenPalindrom;
            longest = currentLongest.length() > longest.length() ? currentLongest : longest;
        }
        return longest;
    }

    // grow outward while both sides match
    public String getPalindrom(int left, int right, String s) {
        String longestPalindrom = "";
        while (left >= 0 && right < s.length() && s.charAt(right) == s.charAt(left)) {
            longestPalindrom = s.substring(left, right + 1);
            left--;
            right++;
        }
        return longestPalindrom;
    }
}
