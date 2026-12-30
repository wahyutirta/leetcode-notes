/*
 * 621. Task Scheduler (Medium)
 * https://leetcode.com/problems/task-scheduler/
 *
 * Problem (in my words):
 *   I get a list of tasks (letters A to Z) and a number n. Each task takes
 *   one unit of time. Two runs of the same letter must have at least n units
 *   of time between them. In each unit, the CPU runs one task or stays idle.
 *   I return the smallest number of units that finishes all the tasks.
 *   Example: tasks = [A,A,A,B,B,B], n = 2 -> 8   (A B idle A B idle A B)
 *   Example: tasks = [A,C,A,B,D,B], n = 1 -> 6
 *   Example: tasks = [A,A,A,B,B,B], n = 3 -> 10
 *   Limits: 1 <= tasks.length <= 10^4
 *           each task is an uppercase letter
 *           0 <= n <= 100
 *
 * Keywords -> what to loop:
 *   "at least n units between"  -> a waiting queue: a task waits until its ready box
 *                                  (the box where it ran + n + 1).
 *   "the least time"            -> run the task with the most left first: a max-heap of
 *                                  counts. The letter does not matter.
 *   "idle"                      -> a box can be empty. Jump over the empty boxes, or use the
 *                                  formula: max(tasks, (most - 1) * (n + 1) + ties).
 */

class Solution {
    public int leastInterval(char[] tasks, int n) {
        int[] taskCounter = new int[26];

        // the box that we fill now
        int num = 0;

        for (char task : tasks) {
            taskCounter[(int) task - (int) 'A'] = taskCounter[(int) task - (int) 'A'] + 1;
        }

        // the counts in a max-heap. The letter does not matter, only how many are left.
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder()); // largest count first

        for (int i = 0; i < 26; i++) {
            if (taskCounter[i] > 0) {
                heap.add(taskCounter[i]);
            }
        }

        // each waiting item: [count left, ready box]. The front is always ready first.
        Deque<int[]> taskWaitingQueue = new ArrayDeque<>();

        while (true) {
            num = num + 1;

            // nothing can run: jump over the empty boxes to the next ready box
            if (heap.isEmpty()) {
                num = taskWaitingQueue.peek()[1];
            }

            while (!taskWaitingQueue.isEmpty() && taskWaitingQueue.peek()[1] <= num) {
                heap.add(taskWaitingQueue.poll()[0]);
            }

            Integer currentTask = heap.poll();

            int taskLeft = currentTask - 1;

            // a finished task does not wait
            if (taskLeft == 0) {

            } else {
                taskWaitingQueue.add(new int[] { taskLeft, num + n + 1 });
            }

            if (heap.isEmpty() && taskWaitingQueue.isEmpty()) {
                break;
            }
        }

        return num;
    }
}
