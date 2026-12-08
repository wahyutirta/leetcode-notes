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
