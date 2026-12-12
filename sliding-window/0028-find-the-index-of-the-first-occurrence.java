class Solution {
    public int strStr(String haystack, String needle) {
        int needleLen = needle.length();
        int haystackLen = haystack.length();
        for (int i = 0; (i + needleLen) <= haystackLen; i++) {
            int j = 0;
            for (j = 0; j < needleLen; j++) {
                char cn = needle.charAt(j);
                char ch = haystack.charAt(i + j);

                if (cn != ch) {
                    break;
                }
            }
            if (j == needleLen) {
                return i;
            }
        }
        return -1;
    }
}
