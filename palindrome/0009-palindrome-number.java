/*
 * 9. Palindrome Number (Easy)
 * https://leetcode.com/problems/palindrome-number/
 *
 * Problem (in my words):
 *   I get an integer x. I return true if x reads the same from the left and
 *   from the right.
 *   Example: 121 -> true
 *   Example: -121 -> false   (from the right, it is 121-)
 *   Example: 10 -> false
 *   Limits: -2^31 <= x <= 2^31 - 1
 *
 * Keywords -> what to loop:
 *   "palindrome number"  -> I compare the first digit (x / power) and the last digit
 *                           (x % 10). I remove the two digits, until no digits are left.
 */

class Solution {
    public boolean isPalindrome(int x) {
        boolean result = true;

        if (x < 0) {
            return false;
        } else if (x < 10) {
            return result;
        } else {
            // leading power of 10, e.g. 12321 -> 10000
            int power = 1;
            while ((x / power) >= 10) {
                power = power * 10;
            }

            while (power != 0) {
                int first = x / power;
                int last = x % 10;

                if (first != last) {
                    result = false;
                    break;
                }

                // remove the first and the last digit
                x = x % power;
                x = x / 10;
                power = power / 100;
            }
        }
        return result;
    }
}
