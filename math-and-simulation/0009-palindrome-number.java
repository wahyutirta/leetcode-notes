class Solution {
    public boolean isPalindrome(int x) {
        boolean result = true;

        if (x < 0) {
            return false;
        } else if (x < 10) {
            return result;
        } else {
            // leading power of 10, e.g. 12321 -> 10000
            int power = 1;
            while ((x / power) >= 10) {
                power = power * 10;
            }

            while (power != 0) {
                int first = x / power;
                int last = x % 10;

                if (first != last) {
                    result = false;
                    break;
                }

                // remove the first and the last digit
                x = x % power;
                x = x / 10;
                power = power / 100;
            }
        }
        return result;
    }
}
