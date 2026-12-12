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
