class Solution {
    public String longestPalindrome(String s) {
        String longest = "";
        for (int i = 0; i < s.length(); i++) {
            String oddPalindrom = getPalindrom(i, i, s);      // center on a character
            String evenPalindrom = getPalindrom(i, i + 1, s); // center between two characters

            String currentLongest = oddPalindrom.length() > evenPalindrom.length() ? oddPalindrom : evenPalindrom;
            longest = currentLongest.length() > longest.length() ? currentLongest : longest;
        }
        return longest;
    }

    // grow outward while both sides match
    public String getPalindrom(int left, int right, String s) {
        String longestPalindrom = "";
        while (left >= 0 && right < s.length() && s.charAt(right) == s.charAt(left)) {
            longestPalindrom = s.substring(left, right + 1);
            left--;
            right++;
        }
        return longestPalindrom;
    }
}
