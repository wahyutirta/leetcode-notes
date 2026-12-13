# 242. Valid Anagram: Python version of 0242-valid-anagram.java (same approach)
from typing import Dict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map_string: Dict[str, int] = {}

        # +1 for each character of s, -1 for each character of t: an anagram cancels to 0
        self.edit_map(s, map_string, 1)
        self.edit_map(t, map_string, -1)

        return self.is_cancel(map_string)

    def edit_map(self, input_s: str, alpha_num: Dict[str, int], val: int) -> None:
        for c in input_s:
            if alpha_num.get(c) is None:
                alpha_num[c] = val
            else:
                alpha_num[c] = alpha_num[c] + val

    def is_cancel(self, map_string: Dict[str, int]) -> bool:
        for val in map_string.values():
            if val != 0:
                return False
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.isAnagram("anagram", "nagaram") is True
    assert s.isAnagram("rat", "car") is False
    # different lengths: no length check is necessary
    assert s.isAnagram("a", "ab") is False
    assert s.isAnagram("ab", "a") is False
    assert s.isAnagram("aacc", "ccac") is False
    # counts larger than 127
    assert s.isAnagram("a" * 200, "a" * 200) is True
    assert s.isAnagram("a" * 200 + "b", "a" * 201) is False
    # the Unicode follow-up
    assert s.isAnagram("été", "éét") is True
    assert s.isAnagram("été", "tée") is False
    print("242 Valid Anagram: all tests passed")
