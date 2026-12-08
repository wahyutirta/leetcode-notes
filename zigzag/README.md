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

**More traps (from my first attempt, in an earlier chat):**
- `i % numRows` only counts **up** (`0 1 2 0 1 2`). No modulo can count back down: use `% cycle` to find the position, then fold the way up with `cycle − step`.
- `i % cycle` without folding gives positions up to `cycle − 1`, but rows only go to `numRows − 1` → `ArrayIndexOutOfBoundsException`.
- The cycle is the length of **one trip** down and back up, not `s.length()`. The string length only decides how many trips there are.
- `String` has no `append`. Arrays have no `join()`: use `String.join("", rows)`.
- Unfilled `String` rows are `null`, and `String.join` writes the text `"null"`. Fill them first with `Arrays.fill(rows, "")`.
- Don't use `Arrays.fill` with `new StringBuilder()`: every row would share **one** builder. Create one per row in a loop.
- `[]String` → `String[]`. `split()` needs an argument, and you don't need it: `s.charAt(i)` reads any character.

**Other approaches:**
- **`String[]` buckets (my first version):** `Arrays.fill(rows, "")`, then `rows[row] += s.charAt(i)` for each character, then `String.join("", rows)`. One pass, but `+=` copies the whole row each time; `StringBuilder[]` avoids that.
- **One list per row** (`List<List<Character>>`, rows created first, `rows.get(row).add(c)`), then join the rows: one pass, O(n).
- **Jump directly, O(n) without lists:** for each row `r` and each cycle start `c`, row `r` gets index `c + r`, and middle rows also get `c + cycle − r`. Each character is visited once.
- `if (numRows >= s.length()) return s;` skips empty passes.
