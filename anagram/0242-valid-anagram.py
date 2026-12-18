# 242. Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/
#
# Problem (in my words):
#   I get two strings s and t. I return true if t has the same letters as s,
#   the same number of times.
#   Example: "anagram", "nagaram" -> true
#   Example: "rat", "car" -> false
#   Limits: 1 <= s.length, t.length <= 5 * 10^4
#           lowercase letters
#
# Keywords -> what to loop:
#   "anagram"       -> I read each character one time, and I count the letters.
#   "same letters"  -> I compare the two counts.

# 242. Valid Anagram: Python version of 0242-valid-anagram.java (same approach)


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return self.get_key_anagram(s) == self.get_key_anagram(t)

    # the key: the 26 letter counts as text, for example "[3, 0, 0, 0, 0, 0, 1, ...]"
    def get_key_anagram(self, s: str) -> str:
        chars = [0] * 26
        for c in s:
            chars[ord(c) - ord("a")] = chars[ord(c) - ord("a")] + 1

        # str() of a list plays the role of Arrays.toString
        return str(chars)


if __name__ == "__main__":
    s = Solution()
    assert s.isAnagram("anagram", "nagaram") is True
    assert s.isAnagram("rat", "car") is False
    # different lengths: no length check is necessary
    assert s.isAnagram("a", "ab") is False
    assert s.isAnagram("ab", "a") is False
    assert s.isAnagram("aacc", "ccac") is False
    assert s.get_key_anagram("anagram") == "[3, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]"
    # the maximum length (5 * 10^4)
    assert s.isAnagram("ab" * 25000, "ba" * 25000) is True
    assert s.isAnagram("a" * 50000, "a" * 49999 + "b") is False
    print("242 Valid Anagram: all tests passed")
