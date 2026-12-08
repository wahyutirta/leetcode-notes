# String search

## General solution

**Fixed-size window:** the window is always as wide as the pattern. Try every start position where the whole pattern still fits, compare character by character, and stop at the first mismatch.

Faster algorithms exist (O(n + m)):
- **KMP:** after a mismatch, reuses what already matched; never moves backward in the text.
- **Rabin-Karp:** compares hash numbers of windows; updates the hash in O(1) as the window slides.

In real code, `haystack.indexOf(needle)` does it in one line.

---

## 28. Find the Index of the First Occurrence in a String (Easy) — `0028-find-the-index-of-the-first-occurrence.java`

https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

**Idea:** outer loop over start `i` while `i + needleLen <= haystackLen`; inner loop over `j`. If the inner loop reaches `j == needleLen`, every character matched → return `i`.

**Complexity:** O(n × m) worst case, O(1) space.

**Why `charAt` never goes out of bounds:** the biggest index read is `i + j`, with `j ≤ needleLen - 1`, so `i + j ≤ i + needleLen - 1 ≤ haystackLen - 1`. If the needle is longer than the haystack, the loop never runs → `-1`.

**Traps I hit:**
- `&&` runs before `||`: `(a && b) || i != -1` kept looping forever.
- Only compared with the **start** of the haystack instead of trying every start.
- `subHaystack == needle` compares objects → `.equals()` (with an **s**).
- `j` declared inside the inner `for` cannot be checked after the loop: declare it before.
- Read `ch` from `needle` instead of `haystack`.
- Returned `i` after every inner loop, even without a match.

**Earlier version:** `haystack.substring(i, i + needleLen).equals(needle)`. Correct, but `substring` creates a new `String` every time, even when the first character already differs.
