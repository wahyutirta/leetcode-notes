import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        Set<String> stringSet = new HashSet<>();
        int left = 0;
        int right = left;
        int longest = 0;

        while (right < s.length()) {
            String currentChar = String.valueOf(s.charAt(right));
            if (stringSet.contains(currentChar)) {
                // duplicate: shrink from the left, right stays
                stringSet.remove(String.valueOf(s.charAt(left)));
                left = left + 1;
            } else {
                // new character: grow to the right
                stringSet.add(currentChar);
                right = right + 1;
            }
            int joined = (String.join("", stringSet)).length();

            if (longest < joined) {
                longest = joined;
            }
        }

        return longest;
    }
}
