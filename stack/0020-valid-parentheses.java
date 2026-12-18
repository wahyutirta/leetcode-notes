/*
 * 20. Valid Parentheses (Easy)
 * https://leetcode.com/problems/valid-parentheses/
 *
 * Problem (in my words):
 *   I get a string of brackets: ( ) [ ] { }. I return true if each closing
 *   bracket closes the newest open bracket of the same type, and no bracket
 *   stays open.
 *   Example: "()" -> true
 *   Example: "()[]{}" -> true
 *   Example: "(]" -> false
 *   Example: "([])" -> true
 *   Example: "([)]" -> false
 *   Limits: 1 <= s.length <= 10^4
 *           only the characters ()[]{}
 *
 * Keywords -> what to loop:
 *   "brackets"             -> I read each character one time.
 *   "newest open bracket"  -> a stack: push each open bracket, pop when it closes.
 */

import java.util.*;

class Solution {
    public boolean isValid(String s) {
        Stack<Character> stack = new Stack<Character>();
        Map<Character, Character> pairs = Map.of(
                '}', '{',
                ')', '(',
                ']', '[');

        if (s.length() % 2 != 0) {
            return false;
        }

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);

            // if not closing
            if (pairs.containsKey(c) == false) {
                stack.push(c);
                // closing without pairs
            } else if (pairs.containsKey(c) && stack.isEmpty()) {
                return false;
            } else {
                if (!stack.isEmpty() && stack.get(stack.size() - 1) != pairs.get(c)) {
                    return false;
                } else {
                    stack.pop();
                }
            }
        }
        return stack.size() == 0;
    }
}
