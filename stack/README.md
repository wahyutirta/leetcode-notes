# Stack

## Tips

**Use a stack when the newest open item must close first. To give the minimum in O(1), each item keeps the minimum at its level.**

| The question | Do this |
|---|---|
| Are the brackets valid? (20) | Push each opening bracket. Each closing bracket must match the top of the stack. If the stack is empty or the top is incorrect, return `false`. At the end, the stack must be empty. |
| Give the minimum of the stack in O(1) (155) | Push the value and the minimum at its level: `min(value, the minimum below)`. After a pop, the new top item has the correct minimum. |

- A string with an odd length is never valid (20).
- With an array or a list and a `top` index, `top` is the number of items. The top item is at `top - 1`. The next free slot is `top` (155).

## General solution

A stack gives back the item that you added last: last in, first out. Use a stack when the newest open item must close first. Also use a stack when you must compare each item with the items before it.

In Java, use `ArrayDeque` (`push`, `pop`, `peek`). In Python, use a `list` (`append`, `pop`, `stack[-1]`).

**Brackets** (20):
- Opening bracket: push it.
- Closing bracket: the top of the stack must be the opening bracket of the same type. Pop it. If the stack is empty or the top is incorrect, the string is not valid.
- At the end, the stack must be empty. If opening brackets remain, the string is not valid.

Fast exit: a string with an odd length is never valid.

**Min stack** (155):
- One `minVal` variable is not sufficient. After a pop, the minimum can go back to an earlier value. One variable does not remember the earlier value.
- Thus, each item keeps the minimum at its level: `[value, min(value, the minimum below)]`. The top item always has the minimum of the full stack.
- `push`, `pop`, `top` and `getMin` are O(1).

```text
push 3   [3,3]
push 5   [3,3] [5,3]
push 1   [3,3] [5,3] [1,1]     getMin = 1
pop      [3,3] [5,3]           getMin = 3: the new top item keeps it
```

- With an array or a list and a `top` index, `top` is the number of items. The top item is at `top - 1`. The next free slot is `top`. A pop only does `top--`. The next push writes over the old item.

Other problems with a stack: 150 Evaluate Reverse Polish Notation, 739 Daily Temperatures (monotonic stack).

---

## 20. Valid Parentheses (Easy) — `0020-valid-parentheses.java` · `0020-valid-parentheses.py`

**Takeaway:** Push each opening bracket. Each closing bracket must match the top of the stack.

https://leetcode.com/problems/valid-parentheses/

**Method:** Push each opening bracket. For a closing bracket, the top of the stack must be its opening pair: pop it. The keys of the map are the **closing** brackets, and the input contains only brackets. Thus, `!pairs.containsKey(c)` means that `c` is an opening bracket.

**Visualization:** The stack after each character. The top of the stack is on the right.

```text
s = "{[]}"                                  s = "([)]"
c   action                 stack            c   action                    stack
{   opening: push          {                (   opening: push             (
[   opening: push          { [              [   opening: push             ( [
]   top [ is the pair: pop {                )   top [ is not (: false     ( [
}   top { is the pair: pop (empty)
end: stack is empty: true
```

**Complexity:** O(n) time, O(n) space.

**Errors that I made:**
- `==` and `!=` on `String` values compare **objects**, not text. Use `.equals()`, or use `char`.
- If the map is `Map<String, String>` and you search with a `char`, the search never finds a key. The key types must be the same.
- For a closing bracket and an **empty** stack, return `false` immediately (`")"`, `"))"`). I changed `empty || wrong` into `!empty && wrong`, and then `"))"` was valid.
- If opening brackets remain at the end (`"(("`), the string is not valid.

**Improvements:**
- Use `stack.peek()`, not `stack.get(stack.size() - 1)`.
- `stack.peek() != pairs.get(c)` compares two `Character` **objects**. It works only because Java uses the same cached objects again for small characters. A safer method is `char top = stack.peek();`, then compare.
- Use `ArrayDeque`, not the old `Stack` class. Or use a `char[]` with a `top` index. This method uses only primitives and is the fastest.
- A method without a map: for `(`, push `)`. For `[`, push `]`. For `{`, push `}`. For a closing bracket, pop and compare the result with `c`.
- The `else if` and `else` branches check conditions that the earlier branches already checked. Change them into one condition: if `stack.isEmpty() || top != expected`, return `false`.

## 155. Min Stack (Medium) — `0155-min-stack.java` · `0155-min-stack.py`

**Takeaway:** Each item keeps the minimum at its level. After a pop, the new top item has the correct minimum.

https://leetcode.com/problems/min-stack/

**The problem in short:** Make a stack class with `push`, `pop`, `top` and `getMin`. Each method must be O(1). `getMin` gives the smallest value in the stack. LeetCode calls `pop`, `top` and `getMin` only when the stack is not empty.

**Method (a list of rows and a count):**
1. Each row is `[value, minimum at this level]`. The minimum at this level is `min(value, the minimum below)`.
2. `topPosition` is the number of items. The top item is at `topPosition - 1`. The next free slot is `topPosition`.
3. `push`: make the row. After a pop, an old row is in the next free slot: `set` writes over it. If there is no old row, `add` puts the row at the end. Then `topPosition++`.
4. `pop`: `topPosition--`. The row stays in the list. Then read the minimum from the new top row. If the stack is empty, set `minVal` back to `Integer.MAX_VALUE`.
5. `top`: the value in the row at `topPosition - 1`.
6. `getMin`: `minVal`.

**Visualization:** the LeetCode example, then one more push. Each row is `[value, min]`.

```text
call      rows in storage              topPosition  minVal  returns
start     (none)                       0            MAX
push(-2)  [-2,-2]                      1            -2
push(0)   [-2,-2] [0,-2]               2            -2
push(-3)  [-2,-2] [0,-2] [-3,-3]       3            -3
getMin    [-2,-2] [0,-2] [-3,-3]       3            -3      -3
pop       [-2,-2] [0,-2] ([-3,-3])     2            -2
top       [-2,-2] [0,-2] ([-3,-3])     2            -2      0
getMin    [-2,-2] [0,-2] ([-3,-3])     2            -2      -2
push(5)   [-2,-2] [0,-2] [5,-2]        3            -2
top       [-2,-2] [0,-2] [5,-2]        3            -2      5
```

- `pop` does not remove the row `[-3,-3]`. The parentheses show that the row is not in the stack: `topPosition` is 2, thus only 2 rows are in the stack.
- After `pop`, the row `[0,-2]` is on top. It keeps the minimum -2. Thus, `getMin` gives -2 without a search.
- `push(5)`: `topPosition` (2) is not equal to `storage.size()` (3). Thus, `set(2, ...)` writes over the old row `[-3,-3]`.

**Complexity:** O(1) time for each call. O(n) space: n is the largest number of items in the stack at one time. `pop` does not make the list smaller.

**Errors that I made:**
- I wanted to make a new array for each push and each pop. That copies all items: O(n) for each call, and about 450 million copies for 30,000 calls. Keep one list and a `top` index: O(1).
- I asked what happens if the minimum is `null`. An `int` cannot be `null`. An `int` field starts at 0, and 0 is not a correct first minimum: `push(5)`, then `getMin()` gives 0. Start at `Integer.MAX_VALUE`.
- In the constructor, `int topPosition = 0;` and `int minVal = Integer.MAX_VALUE;` made new local variables. The fields did not change, and `minVal` stayed 0. Remove the type: `minVal = Integer.MAX_VALUE;`.
- `topPosition` had two meanings: the index of the top item, and the number of items. The first push did not increase it, but the next pushes did. Give it one meaning: the number of items.
- A push after a pop wrote over the top item: `set` used the index of the top item, not the next free slot. `push(1), push(2), pop(), push(3)`, then `top()` gave 2, not 3.
- I thought that each index needs `- 1`, because the indices start at 0. Only the top item is at `topPosition - 1`. The next free slot is `topPosition`. With `- 1`, push wrote over the top item, and `push(1), pop(), push(4)` called `set(-1, ...)`.
- A pop of the last item called `storage.get(-1)` and crashed. When the stack becomes empty, there is no row to read. Set `minVal` back to `Integer.MAX_VALUE`.
- `printf` in `pop` in the submission. Remove the debug output before you submit.

**Traps:**
- After a pop, the minimum can change. One `minVal` variable alone cannot find the earlier minimum.
- Equal minimums: `push(0), push(1), push(0), pop()`. The minimum is still 0. Each row keeps its own minimum, thus this works.
- Pop to empty, then push: the old minimum must go away.
- The values use the full `int` range. `Integer.MAX_VALUE` as the start minimum is safe, because `min(Integer.MAX_VALUE, x)` is always `x`.
- LeetCode never calls `pop`, `top` or `getMin` on an empty stack. Thus, the number of pops is never more than the number of pushes.

**Improvements:**
- `topVal == null` is never true. Remove the check.
- `new Integer(value)` is deprecated, and `javac` gives a warning. Write `row.add(value)`. Java changes the `int` into an `Integer` automatically.
- You can remove the field `minVal`. Read the minimum from the top row: `storage.get(topPosition - 1).get(1)`. If the stack is empty, the minimum below is the new value. Then `pop` only does `topPosition--`.
- Each push makes a new `List<Integer>` with two `Integer` objects. Two `int[]` arrays (`values` and `mins`) of size 30,000 with one `top` index use only primitives. They are faster.
- `ArrayDeque<int[]>` with `push(new int[]{value, min})`, `pop()` and `peek()` needs no index.

**Next step:** Solve 155 again from an empty editor with two `int[]` arrays and one `top` index. Test: pop to empty, then push.
