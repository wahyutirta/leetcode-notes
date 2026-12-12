# 13. Roman to Integer: Python version of 0013-roman-to-integer.java (same approach)
from typing import Dict


class Solution:
    character_map: Dict[str, int] = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000,
    }

    def romanToInt(self, s: str) -> int:
        num = 0
        for i in range(len(s)):
            num = num + self.helper(i, s)
        return num

    # Value of the symbol at i: negative if it is smaller than the next symbol.
    def helper(self, i: int, s: str) -> int:
        tmp_n = 0
        tmp_n1 = 0
        if i == (len(s) - 1):
            tmp_s = s[i]
            tmp_n = self.character_map[tmp_s]
            return tmp_n
        tmp_s = s[i]
        tmp_s1 = s[i + 1]
        tmp_n = self.character_map[tmp_s]
        tmp_n1 = self.character_map[tmp_s1]
        if tmp_n < tmp_n1:
            return -tmp_n
        return tmp_n


if __name__ == "__main__":
    s = Solution()
    assert s.romanToInt("III") == 3
    assert s.romanToInt("LVIII") == 58
    assert s.romanToInt("MCMXCIV") == 1994
    assert s.romanToInt("IV") == 4
    assert s.romanToInt("MMMCMXCIX") == 3999
    print("13 Roman to Integer: all tests passed")
