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
