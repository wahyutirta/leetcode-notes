# 5. Longest Palindromic Substring (Medium)
# https://leetcode.com/problems/longest-palindromic-substring/
#
# Problem (in my words):
#   I get a string s. I return the longest part of s (without gaps) that
#   reads the same from the left and from the right.
#   Example: "babad" -> "bab"   ("aba" is also correct)
#   Example: "cbbd" -> "bb"
#   Limits: 1 <= s.length <= 1000
#           digits and English letters
#
# Keywords -> what to loop:
#   "palindromic"        -> each palindrome has a center.
#   "longest substring"  -> I try each center (i, i) and (i, i + 1), and I go out
#                           while the two ends are the same.

# 5. Longest Palindromic Substring: Python version of 0005-longest-palindromic-substring.java (same approach)


class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = ""
        for i in range(len(s)):
            odd_palindrom = self.get_palindrom(i, i, s)       # center on a character
            even_palindrom = self.get_palindrom(i, i + 1, s)  # center between two characters

            current_longest = odd_palindrom if len(odd_palindrom) > len(even_palindrom) else even_palindrom
            longest = current_longest if len(current_longest) > len(longest) else longest
        return longest

    # grow outward while both sides match
    def get_palindrom(self, left: int, right: int, s: str) -> str:
        longest_palindrom = ""
        while left >= 0 and right < len(s) and s[right] == s[left]:
            longest_palindrom = s[left:right + 1]
            left -= 1
            right += 1
        return longest_palindrom


if __name__ == "__main__":
    s = Solution()
    assert s.longestPalindrome("babad") == "bab"  # "aba" is also accepted by LeetCode
    assert s.longestPalindrome("cbbd") == "bb"
    assert s.longestPalindrome("a") == "a"
    assert s.longestPalindrome("ac") == "a"
    # even center at the last index: the bounds check must come first
    assert s.longestPalindrome("abb") == "bb"
    assert s.longestPalindrome("aaaa") == "aaaa"
    print("5 Longest Palindromic Substring: all tests passed")
