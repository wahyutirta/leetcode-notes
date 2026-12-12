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
