/*
 * 402. Remove K Digits (Medium)
 * https://leetcode.com/problems/remove-k-digits/
 *
 * Problem (in my words):
 *   num is a number as a string. I remove exactly k digits, and the other digits
 *   keep their order. I return the smallest number that is left, as a string,
 *   without zeros at the start. If no digit is left, I return "0".
 *   Example: num = "1432219", k = 3 -> "1219"
 *   Example: num = "10200", k = 1 -> "200"
 *   Example: num = "10", k = 2 -> "0"
 *   Limits: 1 <= k <= num.length <= 10^5
 *           num has only digits
 *           num has no zeros at the start, except the number 0 itself
 *
 * Keywords -> what to loop:
 *   "remove k digits"         -> each digit one time. A pop is a removal: a maximum of k pops.
 *   "the smallest number"     -> a bigger digit before a smaller digit must go. The stack goes
 *                                up from the bottom to the top (a monotonic stack).
 *   k can be left             -> after the loop, pop the k that is left from the top.
 *   "return a string",        -> the answer can have 10^5 digits. Never parse it into an int.
 *   10^5 digits                  Skip the zeros at the start as characters. Empty -> "0".
 */

class Solution {
    public String removeKdigits(String num, int k) {
        char[] charArray = num.toCharArray();
        Deque<Character> d = new ArrayDeque<>();
        int counter = 0;
        for (int i = 0; i < charArray.length; i++) {
            char c = charArray[i];
            while (!d.isEmpty()) {
                char prevC = d.peek().charValue();
                // System.out.printf("prev %c  curr %c %d\n", prevC, c, counter);
                if (counter < k && (int) prevC > (int) c) {
                    d.pop();
                    counter = counter + 1;
                } else {
                    break;
                }
            }
            d.push(c);
        }

        while (counter < k) {
            d.pop();
            counter = counter + 1;
        }

        // StringBuilder sb = new StringBuilder();
        // for (char c : d) { // Stack: bottom → top (left → right)
        //     if (sb.isEmpty() && c != '0') {
        //         sb.append(c);
        //     } else if (!sb.isEmpty()) {
        //         sb.append(c);
        //     }
        // }

        Iterator<Character> it = d.descendingIterator();
        StringBuilder sb = new StringBuilder();
        while (it.hasNext()) {
            char c = it.next();
            if (sb.isEmpty() && c != '0') {
                sb.append(c);
            } else if (!sb.isEmpty()) {
                sb.append(c);
            }
        }
        if (sb.isEmpty()) {
            return "0";
        }
        return sb.toString();
    }
}
