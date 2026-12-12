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
