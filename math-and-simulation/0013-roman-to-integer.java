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
