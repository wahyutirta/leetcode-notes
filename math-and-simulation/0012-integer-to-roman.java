/*
 * 12. Integer to Roman (Medium)
 * https://leetcode.com/problems/integer-to-roman/
 *
 * Problem (in my words):
 *   I get a number num. I return it as a Roman numeral. 4, 9, 40, 90, 400
 *   and 900 use the subtract form: IV, IX, XL, XC, CD, CM.
 *   Example: 3749 -> "MMMDCCXLIX"
 *   Example: 58 -> "LVIII"
 *   Example: 1994 -> "MCMXCIV"
 *   Limits: 1 <= num <= 3999
 *
 * Keywords -> what to loop:
 *   "integer to Roman"  -> no loop: I do the thousands, the hundreds, the tens,
 *                          then the ones.
 *   "one digit"         -> each digit uses the (one, five, ten) letters of its
 *                          position.
 */

class Solution {
    public String intToRoman(int num) {
        int remainder = num;
        String result = "";
        int product = 0;

        product = remainder / 1000;
        remainder = remainder % 1000;
        result = result + intToRoman(product, "M", "M", "M");

        product = remainder / 100;
        remainder = remainder % 100;
        result = result + intToRoman(product, "C", "D", "M");

        product = remainder / 10;
        remainder = remainder % 10;
        result = result + intToRoman(product, "X", "L", "C");

        result = result + intToRoman(remainder, "I", "V", "X");

        return result;
    }

    // Converts one digit (0-9) using the letters for its place.
    public String intToRoman(int num, String one, String five, String ten) {
        if (num == 0) {
            return "";
        }
        if (num == 5) {
            return five;
        }
        if (num % 5 == 4) {
            if (num == 4) {
                return one + five;
            } else {
                return one + ten;
            }
        }
        if (num > 5) {
            return five + appendSmall("", one, num % 5);
        }
        return appendSmall("", one, num);
    }

    public String appendSmall(String res, String toAppend, int n) {
        if (n > 0) {
            res = res + toAppend;
            return appendSmall(res, toAppend, n - 1);
        }
        return res;
    }
}
