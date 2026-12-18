/*
 * 155. Min Stack (Medium)
 * https://leetcode.com/problems/min-stack/
 *
 * Problem (in my words):
 *   I make a stack class with push, pop, top and getMin. Each method must be
 *   O(1). getMin gives the smallest value in the stack.
 *   Example: push(-2), push(0), push(-3), getMin() -> -3, pop(), top() -> 0, getMin() -> -2
 *   Limits: -2^31 <= val <= 2^31 - 1
 *           pop, top and getMin are called only when the stack is not empty
 *           a maximum of 3 * 10^4 calls
 *
 * Keywords -> what to loop:
 *   "design a class"  -> no loop: each method does one small step.
 *   "getMin in O(1)"  -> each item keeps the minimum at its level.
 */

class MinStack {
    // each row is [value, minimum at this level]
    List<List<Integer>> storage;
    // the number of items. The top item is at topPosition - 1. The next free slot is topPosition.
    int topPosition;
    // the minimum of the full stack (the minimum in the top row)
    int minVal;

    public MinStack() {
        storage = new ArrayList<>();
        topPosition = 0;
        minVal = Integer.MAX_VALUE;
    }

    public List<Integer> createRow(int value) {
        List<Integer> row = new ArrayList<>();
        row.add(new Integer(value));
        // the minimum at this level: min(value, minimum below)
        if (minVal > value) {
            minVal = value;
        }
        row.add(new Integer(minVal));

        return row;
    }

    public void push(int value) {
        // after a pop, an old row is in the next free slot: write over it
        if (topPosition != storage.size()) {
            List<Integer> row = createRow(value);
            // array starts from 0, so current top position is number of valid items, next available position is topPosition
            storage.set((topPosition), row);
            topPosition++;
        } else {
            List<Integer> row = createRow(value);

            storage.add(row);
            topPosition++;
        }
    }

    public void pop() {
        // the row stays in storage. The next push writes over it.
        topPosition = topPosition - 1;
        if (topPosition == 0) {
            // the stack is empty: no minimum
            minVal = Integer.MAX_VALUE;
        } else {
            // array starts from 0, so current top position is number of valid items, next available position is topPosition
            List<Integer> row = storage.get(topPosition - 1);
            minVal = row.get(1).intValue();
        }
    }

    public int top() {
        List<Integer> row = storage.get((topPosition - 1));
        Integer topVal = row.get(0);
        if (topVal == null) {
            return Integer.MAX_VALUE;
        }
        return topVal.intValue();
    }

    public int getMin() {
        return minVal;
    }
}

/**
 * Your MinStack object will be instantiated and called as such:
 * MinStack obj = new MinStack();
 * obj.push(value);
 * obj.pop();
 * int param_3 = obj.top();
 * int param_4 = obj.getMin();
 */
