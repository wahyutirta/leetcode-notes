# Zigzag

## General solution

The row pattern repeats in **cycles** of `2 × numRows − 2` characters. For `numRows = 4`, the cycle length is 6:

```
row 0:  step 0                     (step 6 = next cycle)
row 1:  step 1             step 5
row 2:  step 2     step 4
row 3:  step 3
```

For position `i`, `step = i % cycle`:
- **Down** direction (`step < numRows`): row = `step`.
- **Up** direction: row = `cycle − step`. This is the number of steps that remain until the top.

`numRows = 1` is a special case. The cycle length is 0, and `% 0` causes a crash.

---

## 6. Zigzag Conversion (Medium) — `0006-zigzag-conversion.java` · `0006-zigzag-conversion.py`

https://leetcode.com/problems/zigzag-conversion/

**Method:** Fill a `char[]` **one row at a time**. For each row `r`, read the full string. Copy each character that is in row `r` into the next empty position (`pos`).

**Why one row at a time:** In one pass, you cannot know the position of a character in the result. The position depends on the number of characters in the rows **above** it. You know this number only at the end.

**Complexity:** O(n × numRows) time. On LeetCode, this is a maximum of approximately 1,000 × 1,000. O(n) space for the output.

**Errors that I made:**
- `ArrayList.get(i)` on an empty list **throws** an exception. It never returns `null`. Only `Map.get` returns `null`. Make all rows first.
- An inner loop on `j` did nothing. Thus, the code added each character `numRows` times.
- Up direction: `step − numRows` is incorrect. Use `cycle − step`.
- `listResult.add(row)` adds at the **end**, not at index `row`.

**More errors (from my first attempt, in an earlier chat):**
- `i % numRows` only counts **up** (`0 1 2 0 1 2`). No modulo can count down again. Use `% cycle` to find the position. Then use `cycle − step` for the up direction.
- `i % cycle` alone gives positions up to `cycle − 1`. But the rows go only to `numRows − 1`. The result is `ArrayIndexOutOfBoundsException`.
- The cycle is the length of **one trip** down and up again. It is not `s.length()`. The string length sets only the number of trips.
- `String` has no `append` method. Arrays have no `join()` method. Use `String.join("", rows)`.
- If you do not fill the `String` rows, they are `null`. Then `String.join` writes the text `"null"`. Fill them first with `Arrays.fill(rows, "")`.
- Do not use `Arrays.fill` with `new StringBuilder()`. All rows then share **one** builder. Make one builder for each row in a loop.
- `[]String` is incorrect. Write `String[]`. `split()` needs an argument, and you do not need `split()`: `s.charAt(i)` reads all characters.

**Other methods:**
- **`String[]` rows (my first version):** `Arrays.fill(rows, "")`, then `rows[row] += s.charAt(i)` for each character, then `String.join("", rows)`. This method uses one pass, but `+=` copies the full row each time. `StringBuilder[]` prevents this copy.
- **One list for each row:** use `List<List<Character>>`, make the rows first, then `rows.get(row).add(c)`. Then join the rows. One pass, O(n).
- **Jump directly, O(n) without lists:** for each row `r` and each cycle start `c`, row `r` gets index `c + r`. Middle rows also get `c + cycle − r`. The code reads each character one time.
- `if (numRows >= s.length()) return s;` prevents empty passes.
