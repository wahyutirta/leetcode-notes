class Solution {
    public String longestCommonPrefix(String[] strs) {
        String lPrefix = "";

        for (int i = 0; i < strs.length; i++) {
            boolean isMatch = false;
            while (isMatch != true) {
                String currentString = strs[i];

                if (i == 0) {
                    lPrefix = currentString;
                    isMatch = true;
                } else {
                    // every string starts with "": the loop stops before the prefix gets shorter than ""
                    if (currentString.startsWith(lPrefix)) {
                        isMatch = true;
                    } else {
                        lPrefix = lPrefix.substring(0, (lPrefix.length() - 1));
                    }
                }
            }
        }
        return lPrefix;
    }
}
