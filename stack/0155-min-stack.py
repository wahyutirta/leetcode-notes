# 155. Min Stack (Medium)
# https://leetcode.com/problems/min-stack/
#
# Problem (in my words):
#   I make a stack class with push, pop, top and getMin. Each method must be
#   O(1). getMin gives the smallest value in the stack.
#   Example: push(-2), push(0), push(-3), getMin() -> -3, pop(), top() -> 0, getMin() -> -2
#   Limits: -2^31 <= val <= 2^31 - 1
#           pop, top and getMin are called only when the stack is not empty
#           a maximum of 3 * 10^4 calls
#
# Keywords -> what to loop:
#   "design a class"  -> no loop: each method does one small step.
#   "getMin in O(1)"  -> each item keeps the minimum at its level.

# 155. Min Stack: Python version of 0155-min-stack.java (same approach)

INT_MAX = 2**31 - 1  # Integer.MAX_VALUE


class MinStack:
    def __init__(self):
        # each row is [value, minimum at this level]
        self.storage = []
        # the number of items. The top item is at top_position - 1.
        # The next free slot is top_position.
        self.top_position = 0
        # the minimum of the full stack (the minimum in the top row)
        self.min_val = INT_MAX

    def create_row(self, val: int) -> list:
        # the minimum at this level: min(val, minimum below)
        if self.min_val > val:
            self.min_val = val
        return [val, self.min_val]

    def push(self, val: int) -> None:
        row = self.create_row(val)
        if self.top_position != len(self.storage):
            # after a pop, an old row is in the next free slot: write over it
            self.storage[self.top_position] = row
        else:
            self.storage.append(row)
        self.top_position += 1

    def pop(self) -> None:
        # the row stays in storage. The next push writes over it.
        self.top_position -= 1
        if self.top_position == 0:
            # the stack is empty: no minimum
            self.min_val = INT_MAX
        else:
            self.min_val = self.storage[self.top_position - 1][1]

    def top(self) -> int:
        return self.storage[self.top_position - 1][0]

    def getMin(self) -> int:
        return self.min_val


if __name__ == "__main__":
    # LeetCode example
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    assert s.getMin() == -3
    s.pop()
    assert s.top() == 0
    assert s.getMin() == -2

    # one positive value: the minimum is not 0
    s = MinStack()
    s.push(5)
    assert s.getMin() == 5

    # push after a pop: the new item does not write over the top item
    s = MinStack()
    s.push(1)
    s.push(2)
    s.pop()
    s.push(3)
    assert s.top() == 3
    assert s.getMin() == 1

    # pop to empty, then push: the old minimum is gone
    s = MinStack()
    s.push(1)
    s.pop()
    s.push(4)
    assert s.top() == 4
    assert s.getMin() == 4

    # equal minimums
    s = MinStack()
    s.push(0)
    s.push(1)
    s.push(0)
    assert s.getMin() == 0
    s.pop()
    assert s.getMin() == 0
    s.pop()
    assert s.getMin() == 0

    # three pushes, three pops, then three pushes again
    s = MinStack()
    for v in (2, 0, 3):
        s.push(v)
    assert s.getMin() == 0
    s.pop()
    assert s.getMin() == 0
    s.pop()
    assert s.getMin() == 2
    s.pop()
    for v in (5, 6, 4):
        s.push(v)
    assert s.getMin() == 4
    s.pop()
    assert s.top() == 6
    assert s.getMin() == 5

    # the limits of int
    s = MinStack()
    s.push(INT_MAX)
    assert s.getMin() == INT_MAX
    s.push(-(2**31))
    assert s.getMin() == -(2**31)
    s.pop()
    assert s.getMin() == INT_MAX
    print("155 Min Stack: all tests passed")
