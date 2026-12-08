# Zigzag

## General solution

The row pattern repeats in **cycles** of `2 × numRows − 2` characters. For `numRows = 4`, the cycle is 6:

```
row 0:  step 0                     (step 6 = next cycle)
row 1:  step 1             step 5
row 2:  step 2     step 4
row 3:  step 3
```

For position `i`, `step = i % cycle`:
- going **down** (`step < numRows`): row = `step`
- going **up**: row = `cycle − step` ("how many steps are left until the top")

`numRows = 1` is a special case: the cycle would be 0, and `% 0` crashes.

---

## 6. Zigzag Conversion (Medium) — `0006-zigzag-conversion.java`

https://leetcode.com/problems/zigzag-conversion/

**Idea:** fill a `char[]` **row by row**. For each row `r`, scan the whole string and copy every character whose row is `r` into the next empty slot (`pos`).

**Why row by row:** in a single pass, you can't know where a character lands in the answer. That depends on how many characters the rows **above** it get, which you only know at the end.

**Complexity:** O(n × numRows) time (at most about 1,000 × 1,000 on LeetCode), O(n) space for the output.

**Traps I hit:**
- `ArrayList.get(i)` on an empty list **throws**; it never returns `null` (that's `Map.get`). Create all rows first.
- An inner loop over `j` that did nothing → every character added `numRows` times.
- Going up: `step − numRows` is wrong; it's `cycle − step`.
- `listResult.add(row)` adds at the **end**, not at index `row`.

**Other approaches:**
- **One list per row** (`List<List<Character>>`, rows created first, `rows.get(row).add(c)`), then join the rows: one pass, O(n).
- **Jump directly, O(n) without lists:** for each row `r` and each cycle start `c`, row `r` gets index `c + r`, and middle rows also get `c + cycle − r`. Each character is visited once.
- `if (numRows >= s.length()) return s;` skips empty passes.
