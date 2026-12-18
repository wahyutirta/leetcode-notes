# 7. Reverse Integer (Medium)
# https://leetcode.com/problems/reverse-integer/
#
# Problem (in my words):
#   I get a 32-bit signed integer x. I return x with its digits in reverse
#   order. If the result is outside the 32-bit range, I return 0. I cannot
#   use 64-bit numbers.
#   Example: 123 -> 321
#   Example: -123 -> -321
#   Example: 120 -> 21
#   Limits: -2^31 <= x <= 2^31 - 1
#
# Keywords -> what to loop:
#   "reverse the digits"  -> I take the last digit with % 10 and remove it with
#                            / 10, until no digits are left.
#   "32-bit range"        -> I check the range before each multiplication by 10.

# 7. Reverse Integer: Python version of 0007-reverse-integer.java (same approach)


class Solution:
    def reverse(self, x: int) -> int:
        upper = 2_147_483_647
        lower = -2_147_483_648
        if x > upper or x < lower or x == 0:
            return 0
        result = ""
        remainder = 0
        carry = x
        if carry < 0:
            carry = carry * -1
        while carry > 0:
            remainder = carry % 10
            carry = carry // 10
            result = result + str(remainder)

        if x < 0:
            result = "-" + result
        # Python ints never overflow: int() does the job of Long.parseLong
        final_solution = int(result)
        if final_solution > 2_147_483_647 or final_solution < -2_147_483_648:
            return 0
        return int(result)


if __name__ == "__main__":
    s = Solution()
    assert s.reverse(123) == 321
    assert s.reverse(-123) == -321
    assert s.reverse(120) == 21
    assert s.reverse(0) == 0
    # the reversed number does not fit in an int
    assert s.reverse(1534236469) == 0
    assert s.reverse(-2147483648) == 0
    assert s.reverse(1563847412) == 0
    assert s.reverse(-1563847412) == 0
    # the reversed number just fits
    assert s.reverse(1463847412) == 2147483641
    assert s.reverse(-1463847412) == -2147483641
    print("7 Reverse Integer: all tests passed")
