/*
 * 8. String to Integer (atoi) (Medium)
 * https://leetcode.com/problems/string-to-integer-atoi/
 *
 * Problem (in my words):
 *   I get a string s. I skip the spaces at the start. Then I read one
 *   optional sign ('+' or '-'). Then I read digits until the first character
 *   that is not a digit. I return the number, clamped to the 32-bit range.
 *   If there are no digits, I return 0.
 *   Example: "42" -> 42
 *   Example: " -042" -> -42
 *   Example: "1337c0d3" -> 1337
 *   Example: "words and 987" -> 0
 *   Limits: 0 <= s.length <= 200
 *           letters, digits, ' ', '+', '-' and '.'
 *
 * Keywords -> what to loop:
 *   "read the digits"  -> I read each character one time, and I stop at the first
 *                         character that is not a digit.
 *   "32-bit range"     -> I check the range after each digit, with the sign.
 */

class Solution {
    long ascii0 = (long) '0';
    long ascii9 = (long) '9';
    long asciiPlus = (long) '+';
    long asciiMinus = (long) '-';

    public int myAtoi(String s) {
        String input = s.strip();
        long result = 0;
        long sign = 1;

        if (input.length() == 0) {
            return 0;
        }

        for (int i = 0; i < input.length(); i++) {
            char c = input.charAt(i);
            long asciiC = c;
            boolean isValidChar = isValid(asciiC, i == 0);

            if (!isValidChar) {
                break;
            }

            if (i == 0 && isSign(asciiC)) {
                sign = getSign(asciiC);

            } else {
                long newItem = asciTolong(asciiC);
                result = (result * 10) + newItem;
                // stop as soon as the signed value is outside the int range: the long cannot overflow
                if ((result * sign) != numInBand(result, sign))
                    return numInBand(result, sign);
            }

        }
        return (int) numInBand(result, sign);
    }

    // apply the sign, then clamp to the int range
    public int numInBand(long input, long sign) {
        long signedVal = (sign == 0) ? input : (input * sign);

        if (signedVal > Integer.MAX_VALUE) return Integer.MAX_VALUE;
        if (signedVal < Integer.MIN_VALUE) return Integer.MIN_VALUE;
        return (int) signedVal;
    }

    public boolean isValid(long asciiC, boolean isLeading) {
        if (isSign(asciiC) && isLeading) {
            return true;
        }
        if (asciiC >= ascii0 && asciiC <= ascii9) {
            return true;
        }
        return false;

    }

    public long getSign(long asciiC) {
        if (asciiC == asciiMinus) {
            return -1;
        }
        if (asciiC == asciiPlus) {
            return 1;
        }
        return 0;
    }

    public long asciTolong(long asciiC) {
        return asciiC - ascii0;
    }

    public boolean isSign(long asciiC) {
        return asciiC == asciiPlus || asciiC == asciiMinus;
    }
}
