# Parentheses

## General solution

Use a **stack**:
- opening bracket → push it
- closing bracket → the top of the stack must be the matching opening bracket; pop it. Empty stack or wrong top → invalid.
- at the end, the stack must be empty (no openings left over)

Quick exit: an odd length can never be valid.

---

## 20. Valid Parentheses (Easy) — `0020-valid-parentheses.java`

https://leetcode.com/problems/valid-parentheses/

**Idea:** the map's keys are the **closing** brackets, so `!pairs.containsKey(c)` means `c` is an opening bracket. The input only has bracket characters, so "not closing" = "opening".

**Complexity:** O(n) time, O(n) space.

**Traps I hit:**
- `==` / `!=` on `String`s compares **objects**, not text → use `.equals()`, or work with `char`.
- `Map<String, String>` searched with a `char` never finds anything: key types must match.
- A closing bracket with an **empty** stack must return `false` right away (`")"`, `"))"`). I once changed `empty || wrong` into `!empty && wrong`, and `"))"` became valid.
- Leftover openings (`"(("`) → invalid.

**Possible improvements:**
- `stack.peek()` instead of `stack.get(stack.size() - 1)`.
- `stack.peek() != pairs.get(c)` compares two `Character` **objects**. It only works because Java reuses cached objects for small characters. Safer: `char top = stack.peek();` then compare.
- `ArrayDeque` instead of the old `Stack` class, or a `char[]` with a `top` index (all primitives, fastest).
- Trick without a map: on `(` push `)`, on `[` push `]`, on `{` push `}`. For a closing bracket, pop and compare with `c` directly.
- The `else if` and `else` branches re-check things the earlier branches already handled. Both can become one condition: `stack.isEmpty() || top != expected` → `false`.
