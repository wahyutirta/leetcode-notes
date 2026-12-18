/*
 * 22. Generate Parentheses (Medium)
 * https://leetcode.com/problems/generate-parentheses/
 *
 * Problem (in my words):
 *   I get a number n. I return all strings with n "(" and n ")"
 *   where each ")" closes an earlier "(".
 *   Example: n = 3 -> ["((()))", "(()())", "(())()", "()(())", "()()()"]
 *   Example: n = 1 -> ["()"]
 *   Limits: 1 <= n <= 8
 *
 * Keywords -> what to loop:
 *   "n pairs"           -> one answer has 2n characters, so I loop 2n rounds.
 *   "all combinations"  -> I build all answers together, one character in each round.
 *   "well-formed"       -> after each round, I keep a string only if it can still
 *                          become valid: the sum is not below 0, and the characters
 *                          that remain can close all open "(".
 */

import java.util.*;

class Solution {
    HashMap<Character, Integer> charValue = new HashMap<>(Map.of('(', 1, ')', -1));

    public int sumParenthesis(String inputS, int n) {
        int sumResult = 0;
        for (char c : inputS.toCharArray()) {
            sumResult = sumResult + charValue.get(c);
        }
        // too many '(': the characters that remain cannot close them all
        if (sumResult > 2 * n - inputS.length()) {
            return -1;
        }
        return sumResult;
    }

    public List<String> generateParenthesis(int n) {
        List<String> resultList = new ArrayList<>();

        resultList.add("");
        // one round per character: each string tries '(' and ')'
        for (int i = 0; i < (n * 2); i++) {
            List<String> tempResults = new ArrayList<>();
            for (String item : resultList) {
                for (char c : "()".toCharArray()) {
                    String tempString = item + c;
                    int sumTemp = sumParenthesis(tempString, n);
                    // keep only strings that can still become valid
                    if (sumTemp >= 0) {
                        tempResults.add(tempString);
                    }
                }
            }
            resultList = tempResults;
        }
        return resultList;
    }

}
