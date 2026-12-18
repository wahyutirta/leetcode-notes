/*
 * 7. Reverse Integer (Medium)
 * https://leetcode.com/problems/reverse-integer/
 *
 * Problem (in my words):
 *   I get a 32-bit signed integer x. I return x with its digits in reverse
 *   order. If the result is outside the 32-bit range, I return 0. I cannot
 *   use 64-bit numbers.
 *   Example: 123 -> 321
 *   Example: -123 -> -321
 *   Example: 120 -> 21
 *   Limits: -2^31 <= x <= 2^31 - 1
 *
 * Keywords -> what to loop:
 *   "reverse the digits"  -> I take the last digit with % 10 and remove it with
 *                            / 10, until no digits are left.
 *   "32-bit range"        -> I check the range before each multiplication by 10.
 */

class Solution {
    public int reverse(int x) {
        int upper = 2_147_483_647;
        int lower = -2_147_483_648;
        if (x > upper || x < lower || x == 0) {
            return 0;
        }
        String result = "";
        long remainder = 0;
        // long: -2147483648 * -1 does not fit in an int
        long carry = x;
        if (carry >= 0) {
        } else {
            carry = carry * -1;
        }
        while (carry > 0) {
            remainder = carry % 10;
            carry = carry / 10;
            result = result + String.valueOf(remainder);
        }

        if (x >= 0) {
        } else {
            result = "-" + result;
        }
        // the reversed number can be larger than an int: read it as a long first
        long finalSolution = Long.parseLong(result);
        if (finalSolution > 2_147_483_647 || finalSolution < -2_147_483_648) {
            return 0;
        }
        return Integer.parseInt(result);
    }
}
