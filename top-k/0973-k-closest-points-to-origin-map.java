/*
 * 973. K Closest Points to Origin (Medium)
 * https://leetcode.com/problems/k-closest-points-to-origin/
 *
 * Problem (in my words):
 *   I get a list of points [x, y] on a plane and a number k. I return the k
 *   points that are nearest to the origin (0, 0). The distance is the normal
 *   straight-line distance. The k points can be in any order.
 *   Example: points = [[1,3],[-2,2]], k = 1 -> [[-2,2]]
 *   Example: points = [[3,3],[5,-1],[-2,4]], k = 2 -> [[3,3],[-2,4]]   (any order)
 *   Limits: 1 <= k <= points.length <= 10^4
 *           -10^4 <= x, y <= 10^4
 *
 * Keywords -> what to loop:
 *   "k closest"               -> a heap of the distances, and a map: distance -> deque of
 *                                points. One poll for each point.
 *   "distance to the origin"  -> Math.sqrt as a double (my first idea). x*x + y*y as an
 *                                int also works.
 *   equal distances           -> the heap holds the distance one time for each point.
 */

class Solution {
    public int[][] kClosest(int[][] points, int k) {
        // the heap holds the distance one time for each point
        PriorityQueue<Double> p = new PriorityQueue<>(
            (a,b) -> Double.compare(a, b)
        );
        // distance -> the points at this distance. Equal distances share one deque.
        Map<Double, ArrayDeque<int[]>> mapDistance = new HashMap<>();
        int[][] result = new int[k][2];

        for (int i = 0; i < points.length; i++) {
            int[] point = points[i];
            double distance = euclideanDistance(point[0], point[1]);
            ArrayDeque<int[]> item = mapDistance.get(distance);
            if (item == null) {
                item = new ArrayDeque<>();
                item.add(point);
                mapDistance.put(distance, item);
            } else {
                item.add(point);
                mapDistance.put(distance, item);
            }

            p.add(distance);

        }
        // one poll for each point: each poll matches one point in the deque
        for (int i = 0; i < k; i++) {
            Double minDistance = p.poll();

            ArrayDeque<int[]> item;

            item = mapDistance.get(minDistance);
            result[i] = item.remove();

        }
        return result;
    }

    public double euclideanDistance(int x, int y) {
        return Math.sqrt(Math.pow(((double) x - 0), 2) + Math.pow(((double) y - 0), 2));
    }
}
