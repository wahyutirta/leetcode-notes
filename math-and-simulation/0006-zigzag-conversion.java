/*
 * 6. Zigzag Conversion (Medium)
 * https://leetcode.com/problems/zigzag-conversion/
 *
 * Problem (in my words):
 *   I write the string s in a zigzag over numRows rows: down, then
 *   diagonally up, then down again. Then I read the rows from the top to
 *   the bottom, and I return that string.
 *   Example: "PAYPALISHIRING", numRows = 3 -> "PAHNAPLSIIGYIR"
 *   Example: "PAYPALISHIRING", numRows = 4 -> "PINALSIGYAHRPI"
 *   Example: "A", numRows = 1 -> "A"
 *   Limits: 1 <= s.length <= 1000, letters, ',' and '.'
 *           1 <= numRows <= 1000
 *
 * Keywords -> what to loop:
 *   "zigzag"   -> the rows repeat in cycles of 2 * numRows - 2 characters.
 *   "numRows"  -> I read each character one time, and I find its row
 *                 with i % cycle.
 */

class Solution {
    public String convert(String s, int numRows) {
        char[] fullRes = new char[s.length()];
        int fullStep = (numRows == 1) ? numRows : (numRows * 2) - 2;
        int pos = 0; // next empty slot in fullRes

        // finish row 0 completely, then row 1, ...
        for (int r = 0; r < numRows; r++) {
            for (int i = 0; i < s.length(); i++) {
                char c = s.charAt(i);
                int currStep = i % fullStep;
                // going down: row = step; going up: row = steps left until the cycle ends
                int currPos = (currStep < numRows) ? currStep : (fullStep - currStep);
                if (currPos == r) {
                    fullRes[pos] = c;
                    pos++;
                }
            }
        }
        return new String(fullRes);
    }
}
