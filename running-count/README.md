# Running count

**Template:** [Template L: keep the answer so far](../TEMPLATES.md#template-l-keep-the-answer-so-far) for 2672. **Cards:** [Running count](../CARDS.md#running-count).

## Tips

**Keep one count for the full array. A query changes one position, and only the two pairs next to it can change: take away the old pairs, paint, then add the new pairs.**

- Declare the count before the loop. It stays between the queries.
- Do not walk the full array for each query: that is O(n · q). Look only at the left and the right neighbor: O(1).
- If the new value is the same as the old value, no pair changes.

| The question | Do this |
|---|---|
| Paint one position, then count the neighbor pairs with the same color (2672) | Before the paint, take away the old pairs of the position. After the paint, add the new pairs. |
| Change one value, then give a total for the full array | Keep the total. Take away the part of the old value, change the value, then add the part of the new value. |

## General solution

**One count for the full array.** The answer after each query is the count for the full array. A full scan for each query is O(n · q): 100,000 × 100,000 steps at the limit. But one query changes one position, and only two pairs touch that position. All other pairs stay the same.

```text
colors:  a   b   X   c   d
                 ↑ the query paints X
the pairs that can change:  b-X  and  X-c
```

**The method (one loop):**

```java
int pairs = 0;                                        // before the loop
for (int i = 0; i < queries.length; i++) {
    int pos = queries[i][0], color = queries[i][1];
    int old = colors[pos];
    if (old == color) { answer[i] = pairs; continue; }      // no pair changes
    // 1. take away the old pairs (0 is not a color)
    if (old != 0 && pos > 0 && colors[pos - 1] == old) pairs--;
    if (old != 0 && pos < n - 1 && colors[pos + 1] == old) pairs--;
    // 2. paint
    colors[pos] = color;
    // 3. add the new pairs
    if (pos > 0 && colors[pos - 1] == color) pairs++;
    if (pos < n - 1 && colors[pos + 1] == color) pairs++;
    answer[i] = pairs;
}
```

- `answer` is the history: `answer[i]` keeps the count after the query `i`. `colors` is the current state: a later query can paint over a position.
- Take away the old pairs before the paint. After the paint, the old color is gone, and you cannot find its pairs.
- 0 means "no color". Two zeros are not a pair.
- Write `answer[i]` before each `continue`.
- The count can never go below 0. If it does, the code has an error. Do not hide it with `pairs = 0`.

---

## 2672. Number of Adjacent Elements With the Same Color (Medium) — `2672-number-of-adjacent-elements-with-the-same-color.java` · `2672-number-of-adjacent-elements-with-the-same-color.py`

**Takeaway:** Keep one count for the full array. Each query changes only the two pairs next to its position: take away the old pairs, paint, then add the new pairs.

https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/

**The problem in short:** An array of `n` zeros. 0 means "no color". Each query paints one position. After each query, count all neighbor pairs with the same color, in the full array. Two zeros are not a pair.

**Method (running count):**
1. Before the loop: `pairs = 0`.
2. If the new color is the same as the old color, no pair changes. Write `pairs` in the answer, and go to the next query.
3. Before the paint: for each neighbor with the old color, take away 1 (`numOfBrokenColor`). If the old color is 0, take away nothing.
4. Paint.
5. After the paint: for each neighbor with the new color, add 1.
6. `resArray[i] = pairs`.

**Visualization:** `n = 4`, `queries = [[0,2], [1,2], [3,1], [1,1], [2,1]]`

```text
start: colors [0,0,0,0], pairs 0

query  old color  take away  colors after  add  pairs  answer
[0,2]  0          0          [2,0,0,0]     0    0      [0]
[1,2]  0          0          [2,2,0,0]     1    1      [0,1]
[3,1]  0          0          [2,2,0,1]     0    1      [0,1,1]
[1,1]  2          1 (2-2)    [2,1,0,1]     0    0      [0,1,1,0]
[2,1]  0          0          [2,1,1,1]     2    2      [0,1,1,0,2]
```

- After `[3,1]`, the answer is 1. The color 1 makes no pair, but the pair `2-2` from the query `[1,2]` is still in the array.
- `[1,1]` paints over the color 2. The pair `2-2` breaks, thus the count goes from 1 to 0. The count is not reset.
- `answer` is the history: a later query does not change `answer[1]`. `colors` always has the current colors.

**Complexity:** O(n + q) time: O(1) for each query. O(n) space for `colorArray` (the answer array is not included).

**Errors that I made:**
- I thought that a second paint on the same position resets the count. The count is for the full array. A paint changes only the pairs next to the position.
- I counted only the pairs of the new color. "Regardless of colori" means: count the pairs of all colors.
- I asked if I must walk to the ends of the array for each query. That is O(n · q). Only the two neighbors can change.
- I used `i` (the query number) as the position. The position is `query[0]`.
- `pairs` started at 0 for each query. It forgot the pairs from earlier queries. Declare it before the loop.
- I did not take away the old pairs before the paint.
- `numOfBrokenColor` compared the neighbor with the new color, not with the old color. It took away pairs that did not exist. `n = 5`, `[[0,1],[1,1],[3,2],[3,3]]` gave `[0, 1, 1, 0]`, not `[0, 1, 1, 1]`.
- `if (pairs < 0) pairs = 0;` hid that error. The count is never below 0. If it is, the code has an error.
- A query that paints the same color again: the code took away nothing, and added the pairs again. `n = 2`, `[[0,1],[1,1],[1,1]]` gave `[0, 1, 2]`, not `[0, 1, 1]`.
- My first `continue` for the same color skipped `resArray[i] = pairs`. The answer stayed 0.
- `printf` for each query in the submission. It is slow for 100,000 queries. Remove the debug output before you submit.

**Traps:**
- 0 is not a color. Two zeros are not a pair.
- Position 0 has no left neighbor. Position `n - 1` has no right neighbor. With `n = 1`, there are no pairs.
- A query can paint the same color again.
- Take away the old pairs before the paint. After the paint, the old color is gone.

**Improvements:**
- Two lines never run. Remove them: the `if (colorVal == 0)` block, because colors are 1 or more; and `oldColor != newColor` in `numOfBrokenColor`, because the first `if` already skips the same color. (I removed `if (pairs < 0)`: it never ran.)
- You cannot merge the first `if` and the `if (colorVal == 0)` block. The first runs before the old pairs are taken away. The second runs after the paint.
- Change the name `numOfBrokenColor` to `brokenPairs`. It returns 0, −1 or −2.

**Next step:** Solve 2672 again from an empty editor. Test a query that paints the same color again, and `n = 1`.
