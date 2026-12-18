/*
 * 13. Roman to Integer (Easy)
 * https://leetcode.com/problems/roman-to-integer/
 *
 * Problem (in my words):
 *   I get a Roman numeral s. I return its value. If a symbol is smaller than
 *   the next symbol, I subtract it (IV = 4).
 *   Example: "III" -> 3
 *   Example: "LVIII" -> 58
 *   Example: "MCMXCIV" -> 1994
 *   Limits: 1 <= s.length <= 15
 *           only I, V, X, L, C, D, M
 *           the value is from 1 to 3999
 *
 * Keywords -> what to loop:
 *   "Roman symbols"          -> I read each symbol one time.
 *   "smaller before larger"  -> I compare each symbol with the next symbol.
 */

import java.util.*;

class Solution {
    public final Map<String, Integer> characterMap = Map.of(
        "I", 1,
        "V", 5,
        "X", 10,
        "L", 50,
        "C", 100,
        "D", 500,
        "M", 1000
    );

    public int romanToInt(String s) {
        int num = 0;
        for (int i = 0; i < s.length(); i++) {
            num = num + helper(i, s);
        }
        return num;
    }

    // Value of the symbol at i: negative if it is smaller than the next symbol.
    public int helper(int i, String s) {
        int tmpN = 0;
        int tmpN1 = 0;
        if (i == (s.length() - 1)) {
            String tmpS = String.valueOf(s.charAt(i));
            tmpN = characterMap.get(tmpS);
            return tmpN;
        }
        String tmpS = String.valueOf(s.charAt(i));
        String tmpS1 = String.valueOf(s.charAt(i + 1));
        tmpN = characterMap.get(tmpS);
        tmpN1 = characterMap.get(tmpS1);
        if (tmpN < tmpN1) {
            return -tmpN;
        }
        return tmpN;
    }
}
