/*
 * 2672. Number of Adjacent Elements With the Same Color (Medium)
 * https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/
 *
 * Problem (in my words):
 *   I get an array of n zeros (0 = no color) and a list of queries
 *   [index, color]. Each query paints one position. After each query, I
 *   return the number of neighbor pairs with the same color, in the full
 *   array.
 *   Example: n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]] -> [0,1,1,0,2]
 *   Example: n = 1, queries = [[0,100000]] -> [0]
 *   Limits: 1 <= n <= 10^5
 *           1 <= queries.length <= 10^5
 *           0 <= index <= n - 1, 1 <= color <= 10^5
 *
 * Keywords -> what to loop:
 *   "queries", "after each query"  -> one step for each query, not for the array.
 *   "adjacent"                     -> only the two neighbors of the painted position can
 *                                     change.
 */

class Solution {
    public int[] colorTheArray(int n, int[][] queries) {
        int[] colorArray = new int[n];
        int lenQueries = queries.length;
        int[] resArray = new int[lenQueries];

        // one count for the full array. It stays between queries.
        int pairs = 0;

        for (int i = 0; i < lenQueries; i++) {
            int[] query = queries[i];
            int colorVal = query[1];
            int colorPos = query[0];
            // the same color again: no pair changes
            if (colorVal == colorArray[colorPos]) {
                resArray[i] = pairs;
                continue;
            }
            // 1. before the paint: take away the old pairs
            pairs = pairs + numOfBrokenColor(colorArray, colorPos, colorVal);
            // 2. paint
            colorArray[colorPos] = colorVal;

            if (colorVal == 0) {
                resArray[i] = pairs;
                continue;
            }
            // 3. after the paint: add the new pairs
            if (colorPos > 0 && colorArray[colorPos - 1] == colorVal) {
                pairs = pairs + 1;
            }
            if (colorPos <= (colorArray.length - 2) && colorArray[colorPos + 1] == colorVal) {
                pairs = pairs + 1;
            }
            resArray[i] = pairs;
        }

        return resArray;
    }

    // returns 0, -1 or -2: the old pairs that the paint breaks
    public int numOfBrokenColor(int[] colors, int position, int newColor) {
        int broken = 0;
        int oldColor = colors[position];
        // 0 is not a color: it is not in a pair
        if (colors[position] == 0) {
            return 0;
        }
        if (position > 0 && oldColor == colors[position - 1] && oldColor != newColor) {
            broken = broken - 1;
        }
        if (position <= (colors.length - 2) && oldColor == colors[position + 1] && oldColor != newColor) {
            broken = broken - 1;
        }

        return broken;

    }
}
