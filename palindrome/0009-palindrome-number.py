# 9. Palindrome Number (Easy)
# https://leetcode.com/problems/palindrome-number/
#
# Problem (in my words):
#   I get an integer x. I return true if x reads the same from the left and
#   from the right.
#   Example: 121 -> true
#   Example: -121 -> false   (from the right, it is 121-)
#   Example: 10 -> false
#   Limits: -2^31 <= x <= 2^31 - 1
#
# Keywords -> what to loop:
#   "palindrome number"  -> I compare the first digit (x / power) and the last digit
#                           (x % 10). I remove the two digits, until no digits are left.

# 9. Palindrome Number: Python version of 0009-palindrome-number.java (same approach)


class Solution:
    def isPalindrome(self, x: int) -> bool:
        result = True

        if x < 0:
            return False
        elif x < 10:
            return result
        else:
            # leading power of 10, e.g. 12321 -> 10000
            power = 1
            while (x // power) >= 10:
                power = power * 10

            while power != 0:
                first = x // power
                last = x % 10

                if first != last:
                    result = False
                    break

                # remove the first and the last digit
                x = x % power
                x = x // 10
                power = power // 100
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.isPalindrome(121) is True
    assert s.isPalindrome(-121) is False
    assert s.isPalindrome(10) is False
    assert s.isPalindrome(0) is True
    # 11 does not divide 131; 11 divides 132
    assert s.isPalindrome(131) is True
    assert s.isPalindrome(132) is False
    # zeros in the middle: calculate the power one time
    assert s.isPalindrome(10021) is False
    assert s.isPalindrome(1001) is True
    # >= in the power loop
    assert s.isPalindrome(101) is True
    assert s.isPalindrome(2147447412) is True
    print("9 Palindrome Number: all tests passed")
