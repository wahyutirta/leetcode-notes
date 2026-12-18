# 3. Longest Substring Without Repeating Characters (Medium)
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
#
# Problem (in my words):
#   I get a string s. I return the length of the longest substring that has
#   no character two times. A substring is a part of s without gaps.
#   Example: "abcabcbb" -> 3   ("abc")
#   Example: "bbbbb" -> 1   ("b")
#   Example: "pwwkew" -> 3   ("wke")
#   Limits: 0 <= s.length <= 5 * 10^4
#           letters, digits, symbols and spaces
#
# Keywords -> what to loop:
#   "longest substring"  -> a sliding window: right walks to the end of s.
#   "without repeating"  -> left moves forward only when the window has a
#                           repeated character.

# 3. Longest Substring Without Repeating Characters: Python version of 0003-longest-substring-without-repeating-characters.java (same approach)


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        string_set = set()
        left = 0
        right = left
        longest = 0

        while right < len(s):
            current_char = s[right]
            if current_char in string_set:
                # duplicate: shrink from the left, right stays
                string_set.remove(s[left])
                left = left + 1
            else:
                # new character: grow to the right
                string_set.add(current_char)
                right = right + 1
            joined = len("".join(string_set))

            if longest < joined:
                longest = joined

        return longest


if __name__ == "__main__":
    s = Solution()
    assert s.lengthOfLongestSubstring("abcabcbb") == 3
    assert s.lengthOfLongestSubstring("bbbbb") == 1
    assert s.lengthOfLongestSubstring("pwwkew") == 3
    assert s.lengthOfLongestSubstring("") == 0
    assert s.lengthOfLongestSubstring("S") == 1
    assert s.lengthOfLongestSubstring("abc") == 3
    assert s.lengthOfLongestSubstring("au") == 2
    assert s.lengthOfLongestSubstring(" ") == 1
    assert s.lengthOfLongestSubstring("dvdf") == 3
    assert s.lengthOfLongestSubstring("abcbd") == 3
    assert s.lengthOfLongestSubstring("abba") == 2
    print("3 Longest Substring Without Repeating Characters: all tests passed")
