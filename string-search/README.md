# String search

## General solution

**Fixed-size window:** The window always has the same length as the pattern. Try each start position where the full pattern fits. Compare one character at a time, and stop at the first difference.

Faster algorithms are available (O(n + m)):
- **KMP:** After a difference, KMP uses again the part that was equal. It never moves back in the text.
- **Rabin-Karp:** It compares hash numbers of windows. When the window moves, it updates the hash in O(1).

In real code, `haystack.indexOf(needle)` does this in one line.

---

## 28. Find the Index of the First Occurrence in a String (Easy) — `0028-find-the-index-of-the-first-occurrence.java` · `0028-find-the-index-of-the-first-occurrence.py`

https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

**Method:** The outer loop moves the start `i` while `i + needleLen <= haystackLen`. The inner loop moves `j`. If the inner loop gets to `j == needleLen`, all characters are equal. Return `i`.

**Complexity:** O(n × m) in the worst case, O(1) space.

**Why `charAt` never reads outside the string:** The largest index that the code reads is `i + j`, and `j ≤ needleLen - 1`. Thus, `i + j ≤ i + needleLen - 1 ≤ haystackLen - 1`. If the needle is longer than the haystack, the loop does not run, and the result is `-1`.

**Errors that I made:**
- `&&` runs before `||`. Thus, `(a && b) || i != -1` caused an infinite loop.
- I compared only with the **start** of the haystack. Try all start positions.
- `subHaystack == needle` compares objects. Use `.equals()` (with an **s**).
- If you declare `j` in the inner `for`, you cannot examine it after the loop. Declare it before the loop.
- I read `ch` from `needle`, not from `haystack`.
- I returned `i` after each inner loop, also when there was no match.

**Earlier version:** `haystack.substring(i, i + needleLen).equals(needle)`. This is correct, but `substring` makes a new `String` each time. It does this also when the first character is already different.
