# Stack

**Template:** [Template A: monotonic stack](../TEMPLATES.md#template-a-monotonic-stack) for 402, 496, 503, 739, 853 and 901, and [Template K: stack basics](../TEMPLATES.md#template-k-stack-basics) for 20 and 155. **Cards:** [Stack](../CARDS.md#stack).

## Tips

**Use a stack when an item waits for a later item that answers it, and the newest waiting item gets its answer first. To give the minimum in O(1), each item keeps the minimum at its level.**

| The question | Do this |
|---|---|
| Are the brackets valid? (20) | Push each opening bracket. Each closing bracket must match the top of the stack. If the stack is empty or the top is incorrect, return `false`. At the end, the stack must be empty. |
| Give the minimum of the stack in O(1) (155) | Push the value and the minimum at its level: `min(value, the minimum below)`. After a pop, the new top item has the correct minimum. |
| How many days until a warmer day? (739) | Push the index of each day. While today is warmer than the day on top, pop that day `d` and write `answer[d] = i - d`. Then push today. |
| The next greater number in a circular array (503) | Walk two rounds with `i % n`. Push only in round 1. The items that stay in the stack get −1. |
| The next greater number for the values of another array (496) | One pass over the big array with the stack. Store `value → next greater` in a map. Then read the map for each value. |
| The span: the days in a row, back from today, with a price <= today (901) | A stack of `[price, span]`. Pop while the top price <= today, and add its span. Push `[today, span]`. |
| How many car fleets arrive at the target? (853) | Sort the cars by position, from the front. Each car compares its time with the time of the last fleet. A larger time starts a new fleet. A stack is not necessary. |
| Remove k digits to make the smallest number (402) | A stack that goes up from the bottom to the top. While removals are left and the top digit is bigger than the new digit, pop it. After the loop, pop the removals that are left. Skip the zeros at the start, and return `"0"` for an empty answer. |

- A string with an odd length is never valid (20).
- With an array or a list and a `top` index, `top` is the number of items. The top item is at `top - 1`. The next free slot is `top` (155).
- If the answer is a distance, push the index, not the value (739).
- Fill the result with the "not found" value before the loop. Then the loop only writes the answers that it finds (503).
- Read the word "first". "The first greater number to the right" is a stack. "The biggest number to the right" is one pass from the right, with no stack (496).
- An item can keep a count of the items that it removed (its span). Then one pop jumps over many days (901). It is the same idea as the minimum at each level in 155.
- If the answer is a count, and the real order comes from a value (the position), sort first. The direction of the walk decides if you need a stack. From the front, one variable is sufficient. From the back, a stack pops the cars that catch up (853).
- To build the answer from the whole stack, know the read order. An `ArrayDeque` reads from the top to the bottom: use `descendingIterator()`. A `Stack` and a Python list read from the bottom to the top (402).

## General solution

A stack gives back the item that you added last: last in, first out. Use a stack when an item waits for a later item that answers it, and the newest waiting item gets its answer first. A bracket waits for its closing bracket (20). A day waits for a warmer day (739). If the oldest item must get its answer first, use a queue. Also use a stack to remember earlier states: a pop goes back to the earlier state (155).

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

**Next warmer day** (739, monotonic stack):
- The stack holds the indices of the days that still wait for a warmer day. From the bottom to the top, their temperatures never go up. This is a monotonic stack.
- For each day `i`: while the stack is not empty and day `i` is warmer than the day on top, pop that day `d` and write `answer[d] = i - d`. Then push `i`.
- A day that stays in the stack at the end keeps 0.
- Each day goes into the stack one time and comes out a maximum of one time. Thus, the time is O(n), also with the `while` loop inside the `for` loop.

```text
[73, 71, 69, 72]
day 0 (73)  push                          stack [0]
day 1 (71)  push                          stack [0, 1]
day 2 (69)  push                          stack [0, 1, 2]
day 3 (72)  pop 2: answer[2] = 3 - 2 = 1
            pop 1: answer[1] = 3 - 1 = 2
            73 is not colder: push 3      stack [0, 3]
answer = [0, 2, 1, 0]
```

**Next greater number in a circular array** (503):
- Walk two rounds: `i` from 0 to `2n − 1`, and the index is `i % n`. In round 2, each item sees the items before it. Thus, each item sees all other items.
- Push only in round 1. Round 2 only answers the items that still wait.
- Fill `result` with −1 before the loop. The items that stay in the stack keep −1.

**The loop for a monotonic stack** (739, 503):

```text
fill answer with the "not found" value
for each item i:
    while the stack is not empty AND item i answers the top item:
        answer[top] = ...        (739: i - top, 503: nums[i], 496: map.put(top, nums2[i]))
        pop
    push i                       (503: only in round 1)
the items that stay in the stack keep the "not found" value
```

- Put all the rules for a pop in the `while` condition. Then each pass of the `while` loop pops one item, and the loop always stops.
- "Not found" is not known inside the loop. An item is "not found" only if it is still in the stack after the loop.

**Answers that you look up by value** (496):
- Run the stack on `nums2`. When a value pops, store `value → next greater` in a map.
- Then read the map for each value of `nums1`. A value that never popped is not in the map: −1.
- The stack can hold values, not indices, because all values are different.

**Look back: the span** (901):
- Here the current item gets the answer, not the popped items. Each pop adds the span of the popped item to today's span.
- Each item keeps the span that it covers. Thus, the stack does not need the days that a pop removed: the span counts them.
- Each price goes into the stack one time and comes out a maximum of one time. Thus, each call is O(1) on average.

**Groups that merge: car fleets** (853):
- Only the car in front can block a car. Thus, sort the cars by position. The array order has no meaning, and the answer is a count. Thus, the sort does not lose information.
- The time of each car is `(target - position) / speed` as a `double`. A fleet arrives at the time of its front car.
- From the front (version 1): when I visit a car, all cars in front of it are already known. The car joins the last fleet if its time is less than or equal to the time of that fleet. If not, it starts a new fleet. One variable is sufficient.
- From the back (version 2): when I visit a car, the car that blocks it comes later. A stack keeps the fleets. A new car pops each car behind it with a time less than or equal to its time. The size of the stack is the answer. From the bottom to the top, the times go down: a monotonic stack.
- Compare with the fleet, not with the car next to it. The fleet keeps the time of its front car.

**Remove digits: keep the stack going up** (402):
- A bigger digit before a smaller digit makes the number bigger. Thus, when a smaller digit comes, the bigger digits before it go, while removals are left.
- The stack goes up from the bottom to the top (equal digits can stay). The pop is the removal, and the current digit decides which digits go.
- After the loop, the stack goes up. Thus, the biggest digits are at the top. Remove the k that is left from the top.
- The answer is a string of up to 10^5 digits. Skip the zeros at the start as characters. An empty answer is `"0"`.

Other problems with a stack: 150 Evaluate Reverse Polish Notation, 1475 Final Prices With a Special Discount in a Shop and 84 Largest Rectangle in Histogram (monotonic stack).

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

## 402. Remove K Digits (Medium) — `0402-remove-k-digits.java` · `0402-remove-k-digits.py`

**Takeaway:** Keep the digits in a stack that goes up. A smaller digit pops the bigger digits before it while removals are left. After the loop, remove the k that is left from the top. Build the answer as characters: skip the zeros at the start, and return `"0"` for an empty answer.

https://leetcode.com/problems/remove-k-digits/

**The problem in short:** Remove exactly k digits from the number `num` (a string). The other digits keep their order. Return the smallest number that is left, as a string, without zeros at the start.

**Method:**
1. For each digit `c`: while removals are left and the top digit is bigger than `c`, pop the top and count one removal.
2. Push `c`.
3. After the loop, while removals are left, pop the top. The stack goes up, so the top digits are the biggest.
4. Read the stack from the bottom to the top. With an `ArrayDeque`, use `descendingIterator()`. Skip each `'0'` while the answer is still empty.
5. If the answer is empty, return `"0"`.

**Why a bigger digit before a smaller digit must go:** The digits on the left have the biggest weight. In `"1432219"`, a removal of `4` gives `"132219"`, and a removal of `3` gives `"142219"`. The first number is smaller. Thus, remove the first digit that is bigger than the digit after it.

**Visualization:** `num = "1432219"`, `k = 3`. The stack from the bottom to the top.

```text
digit  pops (removals left)       stack after
1      —                          1
4      —                          1 4
3      4 (3 -> 2)                 1 3
2      3 (2 -> 1)                 1 2
2      — (2 is not bigger)        1 2 2
1      2 (1 -> 0)                 1 2 1
9      — (no removals left)       1 2 1 9
answer: "1219"
```

- `num = "12345"`, `k = 2`: no pops in the loop. After the loop, pop `5` and `4`: `"123"`.
- `num = "10200"`, `k = 1`: `1` goes. The stack is `0 2 0 0`. Skip the first `0`: `"200"`.
- `num = "10"`, `k = 2`: the stack becomes empty: `"0"`.

**Complexity:** O(n) time. Each digit goes into the stack one time and comes out a maximum of one time. O(n) space for the stack and the answer.

**Errors that I made:**
- I added the digits with `d.add(c)`, but I read them with `d.peek()` and removed them with `d.remove()`. In an `ArrayDeque`, `add` puts an item on the right, and `peek` and `remove` work on the left. Thus, `peek` always showed the first digit, and nothing was removed. Use only `push`, `peek` and `pop`.
- With `push`, my answer came out in reverse. An `ArrayDeque` reads from the top to the bottom. Use `descendingIterator()`.
- A special branch for the last index removed only one leftover digit, and it did not remove equal digits. `"12345"`, `k = 2` gave `"1234"`, and `"11"`, `k = 1` gave `"11"`. The rule: after the loop, pop the k that is left from the top.
- `if (d.size() == 1 && k == 1) return "0";` patched one test, but it broke others: `"12"`, `k = 1` gave `"0"`, not `"1"`.
- I used `Integer.parseInt` to remove the zeros at the start. `num` can have 10^5 digits, and an `int` holds only 10 digits: `NumberFormatException`. Skip the zeros as characters.
- I checked `d.isEmpty()` for the `"0"` answer. When only zeros are left (`"100"`, `k = 1`), the stack is not empty, but the answer is empty. Examine the answer, not the stack.

**Traps:**
- Equal digits stay: pop only when the top is bigger (`>`), not `>=`.
- k can be left after the loop when the digits only go up.
- Zeros at the start come back after a removal (`"10200"`), although the input has none.
- Never turn the answer into a number.

**Improvements:**
- `char` values compare as numbers: `prevC > c` is sufficient. The casts to `int` are not necessary.
- The two branches that append are the same. Shorter: `if (sb.isEmpty() && c == '0') continue; sb.append(c);`
- `return sb.isEmpty() ? "0" : sb.toString();`
- A `StringBuilder` can be the stack: `append`, `charAt(sb.length() - 1)`, `deleteCharAt(sb.length() - 1)`. Then the answer is already in order.

**Next step:** Solve it again from an empty editor on Jan 2–3. Then write template A (the monotonic stack) from memory.

## 496. Next Greater Element I (Easy) — `0496-next-greater-element-i.java` · `0496-next-greater-element-i.py`

**Takeaway:** Run the 739 stack one time on `nums2`, and store `value → next greater` in a map. Then each value of `nums1` is one map lookup. Only the order of `nums2` matters.

https://leetcode.com/problems/next-greater-element-i/

**The problem in short:** For each value of `nums1`, find it in `nums2`, and return the first greater number to its right in `nums2`, or −1. All values are different, and `nums1` is a subset of `nums2`.

**Method (a stack on nums2, then a map):**
1. Walk `nums2` from the left. While the stack is not empty and the current value is greater than the top value, the top value gets its answer: `map.put(top, current)`. Pop it.
2. Push the current value.
3. For each value of `nums1`: `map.getOrDefault(value, -1)`.

**Visualization:** `nums1 = [4, 1, 2]`, `nums2 = [1, 3, 4, 2]`.

```text
nums2 value   pops: map.put(top, value)   stack after   map after
1             —                           [1]           {}
3             1 -> 3                      [3]           {1: 3}
4             3 -> 4                      [4]           {1: 3, 3: 4}
2             —                           [4, 2]        {1: 3, 3: 4}
end: 4 and 2 stay in the stack, so they are not in the map

nums1:  4 -> not in the map: -1
        1 -> 3
        2 -> not in the map: -1
result = [-1, 3, -1]
```

- 4 is first in `nums1`, but in `nums2` it is at index 2. Only the order of `nums2` decides the answer.

**Complexity:** O(n + m) time: each value of `nums2` goes into the stack one time and comes out a maximum of one time. O(m) space for the stack and the map (m = `nums2.length`).

**Errors that I made:**
- I thought that the different order of `nums1` and `nums2` needs 2n steps. Only the order of `nums2` matters. `nums1` only gives the order of the answers. 2n steps are for a circular array (503).
- My first version stored the biggest number so far, from the left. The problem asks for the **first** greater number to the **right**. For `nums2 = [1, 3, 4, 2]`, it gave 4 for the 2, but 4 is to the left of 2.
- In `findIndex`, the loop increased `val`, not `i`: `for (int i = 0; i < nums.length; val++)`. `i` stayed 0, the loop never stopped, and LeetCode gave Time Limit Exceeded.
- `printf` in the submission. Remove the debug output before you submit.

**Traps:**
- "The first greater number to the right" is a stack. "The biggest number to the right" is one pass from the right, with no stack. Read the word "first".
- It is not circular: there is no second round.
- A value that never pops is not in the map. Its answer is −1.
- All values are different. Thus, the stack can hold values, and each map key is unique.

**Improvements:**
- `Arrays.fill(result, -1)` is not necessary: the second loop writes each position, and `getOrDefault` gives −1.
- `int item = numsGreaterMap.getOrDefault(currVal, -1);` removes `.intValue()`.
- `int top = s.pop(); numsGreaterMap.put(top, currentVal);` replaces `peek()` and `pop()`.
- `ArrayDeque` is faster than `Stack`.
- Before you code, trace the example by hand. The "biggest so far" idea fails on `[1, 3, 4, 2]` before you write any code.

**Next step:** Solve 901 Online Stock Span: the same stack, but it looks to the left.

## 503. Next Greater Element II (Medium) — `0503-next-greater-element-ii.java` · `0503-next-greater-element-ii.py`

**Takeaway:** Walk the array two times with `i % n`. Push only in round 1. Round 2 only answers. The items that stay in the stack have no greater number: −1.

https://leetcode.com/problems/next-greater-element-ii/

**The problem in short:** The array is circular: after the last item, the first item comes again. For each item, give the first greater number after it, in this circular order. If there is no greater number, give −1. There are a maximum of 10,000 items.

**Method (monotonic stack, two rounds):**
1. Fill `result` with −1 ("not found").
2. Walk `i` from 0 to `2n − 1`. The index is `i % n`.
3. While the stack is not empty and the current value is greater than the value on top, the top item gets the answer: `result[top] = nums[i % n]`. Pop it.
4. In round 1 (`i < n`), push `i`. Round 2 only answers the items that still wait.
5. The items that stay in the stack keep −1.

**Visualization:** the LeetCode example `[1, 2, 3, 4, 3]`. The stack shows `index(value)`.

```text
i   i % n  value  pops: result[d] = value   stack after
round 1: push
0   0      1      —                         0(1)
1   1      2      d=0: 2                    1(2)
2   2      3      d=1: 3                    2(3)
3   3      4      d=2: 4                    3(4)
4   4      3      —                         3(4) 4(3)
round 2: no push
5   0      1      —                         3(4) 4(3)
6   1      2      —                         3(4) 4(3)
7   2      3      — (3 is not greater)      3(4) 4(3)
8   3      4      d=4: 4                    3(4)
9   4      3      —                         3(4)
end: index 3 stays in the stack: −1
result = [2, 3, 4, -1, 4]
```

- Index 4 (value 3) gets its answer only in round 2. The 4 at index 3 comes after it in the circular order.
- Index 3 (value 4) is the largest value. No item answers it, thus it keeps −1.

**Complexity:** O(n) time: 2n steps, and each index goes into the stack one time and comes out a maximum of one time. O(n) space for the stack.

**Errors that I made:**
- I thought that 739 skips the day or stops the loop when no warmer day comes. It does neither: the day stays in the stack, and its answer stays 0.
- I thought that each `i` needs an inner loop of 2n steps. That is O(n²). One loop of 2n steps in total is sufficient, with `i % n` as the index.
- My first version gave the answer to the wrong item: the current item got the value from the stack. The item that waits on the stack gets the answer: `result[top] = nums[i % n]`. `[1, 2, 1]` gave `[0, 0, 2]`, not `[2, -1, 2]`.
- An `if` popped only one item. Use a `while` loop, as in 739.
- `result` started at 0. "Not found" is −1.
- A `}` was missing after the `while` body. The `push` went into the `while` loop, and the file did not compile.
- `while (!stackPos.empty())` with an `if` inside: when the `if` was false, nothing popped, and the loop never stopped. This came back in three versions. Put the comparison in the `while` condition.
- I wrote the value from the stack, not the greater current value.
- I tried to find "not found" inside the loop with an `else if`: `valFromArr == 0`, then `i == 2 * top`, then `i == 2 * top - 1`. 0 is a normal value, and inside the loop you cannot know "not found" yet. An item is "not found" if it is still in the stack after the loop.
- My code also pushed in round 2. With −1 written after the loop, the second copies got −1 over correct answers: `[1, 2, 1]` gave `[2, -1, -1]`. Push only in round 1.
- `for (int i = 0; i < stackPos.size(); i++)` with a `pop` inside stopped in the middle: `size()` gets smaller while `i` gets bigger. With `[1, 1, 1, 1, 1]`, 2 items did not get −1. Use `while (!stackPos.empty())`.
- `printf` in the loop: 30 tests of n = 10,000 took 1515 ms. Without it, they took 74 ms.

**Traps:**
- The answer is the greater **number**, not the distance (739 gives the distance).
- An equal value is not greater: use `<`, not `<=`.
- The largest value always gets −1. If all values are equal, all answers are −1. One item gets −1.
- 0 and negative numbers are normal values. Do not use 0 as a sign for "not found".
- In round 1, `push(i)` and `push(i % n)` are the same, because `i < n`.

**Improvements:**
- Use an `int[]` of size n as the stack, with a `top` index (155). 30 tests of n = 10,000 took 74 ms with `Stack<Integer>`, and 18 ms with an `int[]`.
- `int d = stackPos.pop(); result[d] = valFromArr;` replaces `peek()` and `pop()`.
- `.intValue()` is not necessary.
- Read `nums[i % n]` one time, before the `while` loop.
- Without `Arrays.fill`: after the loop, pop each index that stays in the stack and write −1. This works only if round 2 does not push.

**Next step:** Solve 503 again from an empty editor with an `int[]` stack. Before you write each loop, answer the questions of the loop checklist in [How I practice](../README.md#how-i-practice). Use [What to loop](../README.md#what-to-loop) for the first question.

## 739. Daily Temperatures (Medium) — `0739-daily-temperatures.java` · `0739-daily-temperatures.py`

**Takeaway:** The stack holds the days that still wait. When a warmer day comes, pop each colder day `d` and write `answer[d] = i - d`.

https://leetcode.com/problems/daily-temperatures/

**The problem in short:** For each day, give the number of days until a warmer day (a higher temperature). If no warmer day comes, the answer is 0. There are a maximum of 100,000 days.

**Method (monotonic stack, from the left):**
1. The stack holds the indices of the days that still wait for a warmer day.
2. For each day `i`: while the stack is not empty and day `i` is warmer than the day on top, the top day gets its answer: `answer[top] = i - top`. Pop it.
3. Push `i`. Day `i` also waits for its own warmer day.
4. At the end, the days in the stack keep 0.

**Visualization:** the LeetCode example `[73, 74, 75, 71, 69, 72, 76, 73]`. The stack shows `day(temperature)`.

```text
day  temp  pops: answer[d] = i - d        stack after
0    73    —                              0(73)
1    74    d=0: 1 - 0 = 1                 1(74)
2    75    d=1: 2 - 1 = 1                 2(75)
3    71    —                              2(75) 3(71)
4    69    —                              2(75) 3(71) 4(69)
5    72    d=4: 5 - 4 = 1, d=3: 5 - 3 = 2 2(75) 5(72)
6    76    d=5: 6 - 5 = 1, d=2: 6 - 2 = 4 6(76)
7    73    —                              6(76) 7(73)
end: days 6 and 7 stay in the stack: 0
answer = [1, 1, 4, 2, 1, 1, 0, 0]
```

- On day 6, 76 pops only 2 days. But the answer for day 2 is 4: day 5 already popped days 3 and 4. Thus, a count of pops does not give the wait. The index does: `6 - 2 = 4`.
- The stack holds day numbers. The result holds waits. They are different numbers. A pop is the only link: a pop of day `d` on day `i` writes `answer[d] = i - d`.

**Complexity:** O(n) time: each day goes into the stack one time and comes out a maximum of one time. O(n) space for the stack.

**Errors that I made:**
- I read "warmer" as a lower value, and I thought that the answer for day 3 is 1. Warmer is a higher value. The answer is the number of days to wait: day 3 (71) waits for day 5 (72), thus 2.
- I asked about a nested loop (`i` and `j`). It is correct, but O(n²): 100,000 days with the same temperature need about 5 billion steps.
- I wanted to count the pops to get the wait. Some days leave the stack earlier, thus the count is too small. Push the index: the wait is `i - index`.
- I mixed the day numbers in the stack with the waits in the result. I asked why the result has no 3. Day 3 is a day number, and its wait is 0.
- My plan peeked only one time for each day. Day `i` can answer many days: use a `while` loop. On day 5, 72 answers day 4 and day 3.
- My plan pushed `i` only when it answered no day. Always push `i` after the pops: day `i` also waits for a warmer day.

**Traps:**
- Warmer means strictly higher. An equal temperature is not warmer: use `<`, not `<=`.
- The last day always has the answer 0.
- Days with equal temperatures stay in the stack together. One warmer day later pops all of them.

**Improvements:**
- My first version had `while (true)`, two `break`s and an outer `if`. I changed them into one `while` condition: `!s.empty() && temperatures[s.peek()] < temperatures[i]`.
- `int day = s.pop(); answear[day] = i - day;` replaces the three `peek()` calls and the `pop()`.
- `.intValue()` is not necessary. Java unboxes the `Integer` automatically.
- `Stack` is an old class, and it is slow. Use `ArrayDeque<Integer>`, or an `int[]` with a `top` index (155). The `int[]` uses only primitives.
- The name `answear` has a typo. Write `answer`.

**Next step:** Solve 739 again from an empty editor with an `int[]` stack and a `top` index. Then solve 496 Next Greater Element I with the same stack.

## 853. Car Fleet (Medium) — `0853-car-fleet.java` · `0853-car-fleet.py`

**Takeaway:** Sort the cars by position, from the front. Each car compares its time with the time of the last fleet, not with the car next to it. A larger time starts a new fleet. From the front, a stack is not necessary.

https://leetcode.com/problems/car-fleet/

**The problem in short:** Cars drive on one road to a target, and they cannot pass. A car that catches up drives with the car in front. Return the number of fleets that arrive. A car that catches up exactly at the target is in the same fleet.

**My versions:**
1. From the front (nearest to the target first), with one variable for the time of the last fleet. Files: `0853-car-fleet.java` · `0853-car-fleet.py`.
2. From the back (furthest from the target first), with a stack of fleets. Files: `0853-car-fleet-stack.java` · `0853-car-fleet-stack.py`.

**Why a sort is safe:** The array order has no meaning. The real order is the position on the road. Each car keeps its position and its time together in one `double[]`, so no car gets the time of another car. The answer is a count, not indices. Compare 1 Two Sum: it returns indices, so a sort loses them.

**Method (version 1, from the front):**
1. For each car, make `[position, time]`. The time is `(double) (target - position) / speed`.
2. Sort from the largest position to the smallest: `Double.compare(b[0], a[0])`.
3. Start `fleetTime = 0`. All times are more than 0, so the first car always starts a fleet.
4. For each car: if its time is more than `fleetTime`, it cannot catch the fleet in front. Count a new fleet, and set `fleetTime` to its time. If not, it joins the fleet in front: do nothing.

**Method (version 2, from the back):**
1. Make the same `[position, time]` items. Sort from the smallest position to the largest.
2. For each car: while the top car of the stack has a time less than or equal to the time of this car, pop it. The top car is behind, it is faster, and this car blocks it.
3. Push this car. It stands for its fleet.
4. Return the size of the stack.

**Why version 1 needs no stack:** From the front, all cars in front of a car are already known when I visit it. Its answer is final at that time. From the back, the car that blocks a car comes later. The stack lets a later car change an earlier answer: that is the pop. From the bottom to the top, the times in the stack go down. Thus, version 2 is a monotonic stack.

**Visualization:** example 1, `target = 12`.

```text
version 1 (from the front)
position  time   fleetTime before   result
10        1      0                  1 > 0: new fleet (1)
8         1      1                  1 <= 1: joins
5         7      1                  7 > 1: new fleet (2)
3         3      7                  3 <= 7: joins
0         12     7                  12 > 7: new fleet (3)

version 2 (from the back)
position  time   pops                     stack after (bottom -> top)
0         12     —                        [12]
3         3      —                        [12, 3]
5         7      3 (car 3 catches car 5)  [12, 7]
8         1      —                        [12, 7, 1]
10        1      1 (they meet at 12)      [12, 7, 1]
```

- Version 2, position 3: when I pushed it, I did not know that car 5 blocks it. Car 5 came later, and its pop changed the answer.

**Complexity:** O(n log n) time for the sort. The loop is O(n). In version 2, each car goes into the stack one time and comes out a maximum of one time. O(n) space for the `cars` array. Version 2 also uses O(n) for the stack.

**Errors that I made:**
- My first helper divided by a position: `(target - posNewCar) / posMeetPoint`. The time is the distance divided by the speed.
- `int / int` removes the fraction. `(target - position[i]) / speed[i]` without a cast gave 2 and 2 for the real times 2.5 and 2.0 (`target = 10, position = [0, 6], speed = [4, 2]`). Cast first: `(double) (target - position[i]) / speed[i]`.
- My first version visited the cars in the input order. The input is not sorted by position. Sort first.
- My first version compared the times with `==`. A car behind with a smaller time is faster, and it also catches up. Use `<=`. Also, `==` on `double` values is not safe.
- My first version added 1 when a car caught up. A car that joins a fleet does not make a new fleet.
- My first version pushed indices, but it compared with one fleet position and the smallest speed of all cars. The stack did nothing. A fleet arrives at the time of its front car.
- Version 2: my pop condition was the wrong way: `currCar[1] <= prevCar[1]`. The cars in the stack are behind. Pop when the car behind has the smaller time: `prevCar[1] <= currCar[1]`. Example 1 gave 1, not 3.
- Version 1: I compared each car with the car next to it (`cars[i-1]`), not with the fleet. With the times `5, 2, 4` from the front, the car with time 4 joins the fleet with time 5. Its neighbor has the time 2, so my code counted a new fleet. Example 1 gave 4.
- Version 1: I sorted from the back, and my two branches were the wrong way: I counted a fleet when a car joined. Example 1 gave 5, then 2.
- A `;` was missing after `new ArrayDeque<>()`.

**Traps:**
- A car can only be blocked by a car in front of it. Before you write `<` or `<=`, say in words which car is in front and which car is behind.
- Two cars that meet exactly at the target are one fleet. Thus, a car with an equal time joins: a new fleet needs `>`, not `>=`.
- Cast to `double` before the division.

**Improvements:**
- `for (double[] car : cars)` is shorter than the index loop.
- Version 2: put the condition in the `while`: `while (!s.isEmpty() && s.peek()[1] <= car[1]) s.pop();`. Then you do not need the `if`, the `else` and the `break`.

**Next step:** Solve version 1 again from an empty editor on Jan 1–2. Then solve 402 Remove K Digits.

## 901. Online Stock Span (Medium) — `0901-online-stock-span.java` · `0901-online-stock-span.py`

**Takeaway:** A stack of `[price, span]`. Pop each top price that is less than or equal to today's price, and add its span. One pop jumps over all the days that the popped day already covered.

https://leetcode.com/problems/online-stock-span/

**The problem in short:** `next(price)` gives one more day. Return the number of days in a row, back from today, with a price less than or equal to today's price. Today counts.

**Method (a stack of [price, span]):**
1. Start with `countDay = 1`: today.
2. While the stack is not empty and the top price is less than or equal to today's price: add the top span to `countDay`, and pop.
3. Push `[price, countDay]`. Return `countDay`.

**Visualization:** the LeetCode example.

```text
next(price)  pops (add the span)   countDay   stack after (bottom -> top)
100          —                     1          [100,1]
80           —                     1          [100,1] [80,1]
60           —                     1          [100,1] [80,1] [60,1]
70           [60,1]                2          [100,1] [80,1] [70,2]
60           —                     1          [100,1] [80,1] [70,2] [60,1]
75           [60,1] [70,2]         4          [100,1] [80,1] [75,4]
85           [75,4] [80,1]         6          [100,1] [85,6]
```

- `next(85)`: the pop of `[75,4]` adds 4 days at once (75, 60, 70, 60). The stack does not keep those days, because the span counts them.

**Complexity:** each price goes into the stack one time and comes out a maximum of one time. Thus, `next` is O(1) on average. O(n) space.

**Errors that I made:** None. My first version passed. Then I changed `Stack<List<Integer>>` to `ArrayDeque<int[]>`.

**Traps:**
- "Less than or equal": an equal price continues the span. Use `<=`, not `<`.
- Today counts: start at 1.
- `ArrayDeque` has `isEmpty()`, not `empty()`. On an empty `ArrayDeque`, `peek()` returns `null`.

**Improvements:**
- Put the condition in the `while`: `while (!ad.isEmpty() && ad.peek()[0] <= price)`. Then you do not need the `if`, the `else` and the `break`.
- `countDay = countDay + ad.pop()[1];` reads the span and pops in one line.
- Remove the commented-out `storage` lines.
- Declare the field as `Deque<int[]>`: the type of a field can be the interface.

**Next step:** Solve 1475 Final Prices With a Special Discount in a Shop: the next smaller or equal price. Then try 84 Largest Rectangle in Histogram.
