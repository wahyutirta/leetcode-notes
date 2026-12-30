/*
 * 767. Reorganize String (Medium)
 * https://leetcode.com/problems/reorganize-string/
 *
 * Problem (in my words):
 *   I get a string s. I put its letters in a new order, so that no two
 *   neighbors are the same letter. I return one such string, or "" if no
 *   such order exists.
 *   Example: "aab" -> "aba"
 *   Example: "aaab" -> ""
 *   Limits: 1 <= s.length <= 500
 *           s has only lowercase English letters
 *
 * Keywords -> what to loop:
 *   "no two neighbors are the same"  -> a cooldown of 1: a letter placed at position i is
 *                                       ready at i + 2. It is 621 with n = 1.
 *   "any order"                      -> place the letter with the most left first: a max-heap of
 *                                       [letter, count left].
 *   "or return \"\""                 -> not possible if no letter is ready for the next
 *                                       position. Fast test: most copies > (length + 1) / 2.
 */

class Solution {
    public String reorganizeString(String s) {
        int CHAR_POS = 0;
        int COUNTER_POS = 1;
        int WAIT_POS = 2;
        int[] stringCounter = new int[26];
        char[] charResult = new char[s.length()];

        for (char c : s.toCharArray()) {
            stringCounter[(int) c - (int) 'a'] = stringCounter[(int) c - (int) 'a'] + 1;
        }

        // a max-heap of [letter, count left, ready position]: the letter with the most left comes first
        PriorityQueue<int[]> heap = new PriorityQueue<>(
                (a, b) -> Integer.compare(b[COUNTER_POS], a[COUNTER_POS]));

        for (int i = 0; i < 26; i++) {
            if (stringCounter[i] > 0) {
                heap.add(new int[] { (int) 'a' + i, stringCounter[i], 0 });
            }

        }

        // 621 with n = 1: a letter placed at position i waits until position i + 2
        Deque<int[]> charWaitingQueue = new ArrayDeque<>();

        int i = 0;
        while (true) {

            while (!charWaitingQueue.isEmpty() && charWaitingQueue.peek()[WAIT_POS] <= i) {
                int[] toPoll = charWaitingQueue.poll();
                if (toPoll[COUNTER_POS] > 0) {
                    heap.add(toPoll);
                }
            }

            int[] curr = heap.poll();
            charResult[i] = (char) curr[CHAR_POS];
            int leftToPlace = curr[COUNTER_POS] - 1;
            if (leftToPlace > 0) {
                charWaitingQueue.add(new int[] { curr[CHAR_POS], leftToPlace, i + 1 + 1 });
            }

            i++;

            if (heap.isEmpty() && charWaitingQueue.isEmpty()) {
                break;
            }
            // no letter is ready for the next position: the string is not possible
            if (heap.isEmpty() && charWaitingQueue.peek()[WAIT_POS] > i) {
                break;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (char c : charResult) {
            if (c != '\u0000') {
                sb.append(c);
            }
        }
        if (sb.length() != s.length()) {
            return "";
        }
        return sb.toString();
    }
}
