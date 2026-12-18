/*
 * 739. Daily Temperatures (Medium)
 * https://leetcode.com/problems/daily-temperatures/
 *
 * Problem (in my words):
 *   I get the temperature of each day. For each day, I return the number of
 *   days until a warmer day. If no warmer day comes, I return 0.
 *   Example: [73,74,75,71,69,72,76,73] -> [1,1,4,2,1,1,0,0]
 *   Example: [30,40,50,60] -> [1,1,1,0]
 *   Example: [30,60,90] -> [1,1,0]
 *   Limits: 1 <= temperatures.length <= 10^5
 *           30 <= temperatures[i] <= 100
 *
 * Keywords -> what to loop:
 *   "each day"    -> I look at each day one time: n steps.
 *   "warmer day"  -> a stack of the days that still wait. A while loop pops
 *                    until the top is not colder.
 */

class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int[] answear = new int[temperatures.length];
        // the indices of the days that still wait for a warmer day
        Stack<Integer> s = new Stack<>();

        for (int i = 0; i < temperatures.length; i++) {
            // if not empty, lets answear stack first
            while (!s.empty() && temperatures[s.peek().intValue()] < temperatures[i]) {
                // if current day answear waiting day, pop it
                answear[s.peek().intValue()] = i - s.peek().intValue();
                s.pop();

            }
            // lets make the current day wait
            s.push(i);
        }
        return answear;
    }
}
