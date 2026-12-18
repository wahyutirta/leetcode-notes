/*
 * 17. Letter Combinations of a Phone Number (Medium)
 * https://leetcode.com/problems/letter-combinations-of-a-phone-number/
 *
 * Problem (in my words):
 *   I get a string of digits from 2 to 9. Each digit has letters, as on a
 *   phone keypad: 2 = abc, 3 = def, ..., 7 = pqrs, 9 = wxyz. I return all
 *   strings that the digits can type, in any order.
 *   Example: "23" -> ["ad","ae","af","bd","be","bf","cd","ce","cf"]
 *   Example: "2" -> ["a","b","c"]
 *   Limits: 1 <= digits.length <= 4
 *           each digit is from 2 to 9
 *
 * Keywords -> what to loop:
 *   "all combinations"  -> I build all answers together, one letter in each round.
 *   "digits"            -> one round for each digit: an answer has one letter for
 *                          each digit.
 */

import java.util.*;

class Solution {
    public List<String> letterCombinations(String digits) {
        List<String> resultList = new ArrayList<>();
        if (digits.isEmpty()) {
            return resultList;
        }

        List<String> digitStrings = new ArrayList<>();
        Map<Character, String> phoneDict = new HashMap<>();
        phoneDict.put('2', "abc");
        phoneDict.put('3', "def");
        phoneDict.put('4', "ghi");
        phoneDict.put('5', "jkl");
        phoneDict.put('6', "mno");
        phoneDict.put('7', "pqrs");
        phoneDict.put('8', "tuv");
        phoneDict.put('9', "wxyz");

        for (char digit : digits.toCharArray()) {
            digitStrings.add(phoneDict.get(digit));
        }

        resultList.add("");

        // one round per digit: every string so far gets every letter
        for (String digitString : digitStrings) {
            List<String> tempResultList = new ArrayList<>();
            for (String resultItem : resultList) {
                for (char ch : digitString.toCharArray()) {
                    tempResultList.add(resultItem + ch);
                }
            }
            resultList = tempResultList;
        }

        return resultList;
    }
}
