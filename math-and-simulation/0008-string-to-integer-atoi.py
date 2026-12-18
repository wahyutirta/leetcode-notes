# 8. String to Integer (atoi) (Medium)
# https://leetcode.com/problems/string-to-integer-atoi/
#
# Problem (in my words):
#   I get a string s. I skip the spaces at the start. Then I read one
#   optional sign ('+' or '-'). Then I read digits until the first character
#   that is not a digit. I return the number, clamped to the 32-bit range.
#   If there are no digits, I return 0.
#   Example: "42" -> 42
#   Example: " -042" -> -42
#   Example: "1337c0d3" -> 1337
#   Example: "words and 987" -> 0
#   Limits: 0 <= s.length <= 200
#           letters, digits, ' ', '+', '-' and '.'
#
# Keywords -> what to loop:
#   "read the digits"  -> I read each character one time, and I stop at the first
#                         character that is not a digit.
#   "32-bit range"     -> I check the range after each digit, with the sign.

# 8. String to Integer (atoi): Python version of 0008-string-to-integer-atoi.java (same approach)

INT_MAX = 2_147_483_647
INT_MIN = -2_147_483_648


class Solution:
    ascii_0 = ord("0")
    ascii_9 = ord("9")
    ascii_plus = ord("+")
    ascii_minus = ord("-")

    def myAtoi(self, s: str) -> int:
        input_s = s.strip()
        result = 0
        sign = 1

        if len(input_s) == 0:
            return 0

        for i in range(len(input_s)):
            c = input_s[i]
            ascii_c = ord(c)
            is_valid_char = self.is_valid(ascii_c, i == 0)

            if not is_valid_char:
                break

            if i == 0 and self.is_sign(ascii_c):
                sign = self.get_sign(ascii_c)
            else:
                new_item = self.asci_to_long(ascii_c)
                result = (result * 10) + new_item
                # stop as soon as the signed value is outside the int range
                if (result * sign) != self.num_in_band(result, sign):
                    return self.num_in_band(result, sign)

        return self.num_in_band(result, sign)

    # apply the sign, then clamp to the int range
    def num_in_band(self, input_value: int, sign: int) -> int:
        signed_val = input_value if sign == 0 else input_value * sign

        if signed_val > INT_MAX:
            return INT_MAX
        if signed_val < INT_MIN:
            return INT_MIN
        return signed_val

    def is_valid(self, ascii_c: int, is_leading: bool) -> bool:
        if self.is_sign(ascii_c) and is_leading:
            return True
        if self.ascii_0 <= ascii_c <= self.ascii_9:
            return True
        return False

    def get_sign(self, ascii_c: int) -> int:
        if ascii_c == self.ascii_minus:
            return -1
        if ascii_c == self.ascii_plus:
            return 1
        return 0

    def asci_to_long(self, ascii_c: int) -> int:
        return ascii_c - self.ascii_0

    def is_sign(self, ascii_c: int) -> bool:
        return ascii_c == self.ascii_plus or ascii_c == self.ascii_minus


if __name__ == "__main__":
    s = Solution()
    assert s.myAtoi("42") == 42
    assert s.myAtoi("   -042") == -42
    assert s.myAtoi("1337c0d3") == 1337
    assert s.myAtoi("0-1") == 0
    assert s.myAtoi("words and 987") == 0
    assert s.myAtoi("") == 0
    assert s.myAtoi("+") == 0
    assert s.myAtoi("+-12") == 0
    assert s.myAtoi("   +0 123") == 0
    assert s.myAtoi("00000000000012345678") == 12345678
    # clamp to the int range
    assert s.myAtoi("2147483648") == INT_MAX
    assert s.myAtoi("-2147483648") == INT_MIN
    assert s.myAtoi("-91283472332") == INT_MIN
    assert s.myAtoi("9223372036854775808") == INT_MAX
    assert s.myAtoi("99999999999999999999999") == INT_MAX
    print("8 String to Integer (atoi): all tests passed")
