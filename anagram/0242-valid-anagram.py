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
