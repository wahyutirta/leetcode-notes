/*
 * 853. Car Fleet (Medium)
 * https://leetcode.com/problems/car-fleet/
 *
 * Problem (in my words):
 *   n cars drive on one road to the same target. Each car has a start position
 *   and a speed. A car cannot pass the car in front of it. When it catches up,
 *   it drives at the speed of that car. Cars that drive together are one fleet.
 *   A car that catches up exactly at the target is also in that fleet. I return
 *   the number of fleets that arrive at the target.
 *   Example: target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3] -> 3
 *   Example: target = 10, position = [3], speed = [3] -> 1
 *   Example: target = 100, position = [0,2,4], speed = [4,2,1] -> 1
 *   Limits: 1 <= n <= 10^5
 *           0 < target <= 10^6
 *           0 <= position[i] < target, all values of position are different
 *           0 < speed[i] <= 10^6
 *
 * Keywords -> what to loop:
 *   "cannot pass"           -> only the car in front can block a car. Sort by position.
 *   "number of fleets"      -> the answer is a count, not indices. Thus, a sort is safe.
 *   "arrive at the target"  -> compare the times: (target - position) / speed as a double.
 *   from the back           -> the car that blocks a car comes later. A stack keeps the
 *                              fleets. A new car pops the cars behind it that catch up.
 */

class Solution {
    public int carFleet(int target, int[] position, int[] speed) {
        // each item: one fleet, kept as the car at its front
        Deque<double[]> s = new ArrayDeque<>();
        double[][] cars = new double[position.length][2];

        for (int i = 0; i < position.length; i++) {
            cars[i][0] = position[i];
            cars[i][1] = (double) (target - position[i]) / (double) speed[i];
        }
        Arrays.sort(cars,
        // furthest to nearest to target [0, 1, 4, 5] where target is 12
            (a, b) -> Double.compare(a[0], b[0])
        );

        for (int i = 0; i < cars.length; i++) {
            double[] currCar = cars[i];
            while(!s.isEmpty()){
                double[] prevCar = s.peek();
                if (prevCar[1] <= currCar[1]){
                    // previous car is further and having smaller time which means faster but blocked by current car thus we will pop and mark current car as "fleet" in stack
                    s.pop();
                } else {
                    break;
                }
            }
            s.push(currCar);
        }

        return s.size();
    }
}
