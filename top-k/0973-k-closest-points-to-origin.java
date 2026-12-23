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
 *   "k closest"               -> a heap ordered by the distance. poll() k times.
 *   "distance to the origin"  -> compare x*x + y*y as an int (a maximum of 2 * 10^8).
 *                                The square root is not necessary.
 *   "any order"               -> the order of the k points does not matter.
 */

class Solution {
    public int[][] kClosest(int[][] points, int k) {
        // a min-heap of the points, ordered by x*x + y*y.
        // The limits keep x*x + y*y at a maximum of 2 * 10^8, so an int and Integer.compare are safe.
        PriorityQueue<int[]> p = new PriorityQueue<>(
            (a,b) -> Integer.compare((a[0]*a[0]) + (a[1]*a[1]), (b[0]*b[0]) + (b[1]*b[1]))
        );

        int[][] result = new int[k][2];

        for (int i = 0; i < points.length; i++) {
            int[] point = points[i];
            p.add(point);

        }
        // the k nearest points come out first. Equal distances are no problem: each point is its own item.
        for (int i = 0; i < k; i++) {
            int[] point = p.poll();

            result[i] = point;

        }
        return result;
    }

}
