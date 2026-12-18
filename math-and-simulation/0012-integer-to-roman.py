# 12. Integer to Roman (Medium)
# https://leetcode.com/problems/integer-to-roman/
#
# Problem (in my words):
#   I get a number num. I return it as a Roman numeral. 4, 9, 40, 90, 400
#   and 900 use the subtract form: IV, IX, XL, XC, CD, CM.
#   Example: 3749 -> "MMMDCCXLIX"
#   Example: 58 -> "LVIII"
#   Example: 1994 -> "MCMXCIV"
#   Limits: 1 <= num <= 3999
#
# Keywords -> what to loop:
#   "integer to Roman"  -> no loop: I do the thousands, the hundreds, the tens,
#                          then the ones.
#   "one digit"         -> each digit uses the (one, five, ten) letters of its
#                          position.

# 12. Integer to Roman: Python version of 0012-integer-to-roman.java (same approach)


class Solution:
    def intToRoman(self, num: int) -> str:
        remainder = num
        result = ""
        product = 0

        product = remainder // 1000
        remainder = remainder % 1000
        result = result + self.digit_to_roman(product, "M", "M", "M")

        product = remainder // 100
        remainder = remainder % 100
        result = result + self.digit_to_roman(product, "C", "D", "M")

        product = remainder // 10
        remainder = remainder % 10
        result = result + self.digit_to_roman(product, "X", "L", "C")

        result = result + self.digit_to_roman(remainder, "I", "V", "X")

        return result

    # Converts one digit (0-9) using the letters for its place.
    # (The Java overloads intToRoman; Python has no overloading.)
    def digit_to_roman(self, num: int, one: str, five: str, ten: str) -> str:
        if num == 0:
            return ""
        if num == 5:
            return five
        if num % 5 == 4:
            if num == 4:
                return one + five
            else:
                return one + ten
        if num > 5:
            return five + self.append_small("", one, num % 5)
        return self.append_small("", one, num)

    def append_small(self, res: str, to_append: str, n: int) -> str:
        if n > 0:
            res = res + to_append
            return self.append_small(res, to_append, n - 1)
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.intToRoman(3749) == "MMMDCCXLIX"
    assert s.intToRoman(58) == "LVIII"
    assert s.intToRoman(1994) == "MCMXCIV"
    assert s.intToRoman(1) == "I"
    assert s.intToRoman(4) == "IV"
    assert s.intToRoman(9) == "IX"
    assert s.intToRoman(40) == "XL"
    assert s.intToRoman(3999) == "MMMCMXCIX"
    print("12 Integer to Roman: all tests passed")
