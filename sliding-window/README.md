# Sliding window

**Template:** [Template G: sliding window](../TEMPLATES.md#template-g-sliding-window) for 3 and 28. **Cards:** [Sliding window](../CARDS.md#sliding-window).

## Tips

**For a contiguous subarray or substring, `right` adds an element to the window, and `left` removes an element. The two pointers never move back.**

| The question | Do this |
|---|---|
| Find the longest valid window (3) | Add `s[right]`. While the window is not valid, remove `s[left]` and move `left`. |
| Find the shortest valid window | Add `nums[right]`. While the window is valid, record the result, remove `nums[left]` and move `left`. |
| Use a window of fixed size `k` (28) | Add the new element. Then remove the element at `right - k`. |

- For sums with negative numbers, a sliding window does not work. Use prefix sum + hashmap ([prefix-sum](../prefix-sum/)).

## General solution

Use this method for a **contiguous** part of an array or string (a subarray or a substring). The problem usually asks for the "longest", the "shortest", or "how many".

- `right` moves right and **adds** an element to the window.
- `left` moves right and **removes** an element from the window.
- The two pointers move only forward. Thus, the method adds each element one time and removes it one time. This is **O(n)**. A check of all substrings is slower.

Three types:

```
fixed size k:      add nums[r]; if r >= k, remove nums[r - k]; check the answer

longest valid:     add s[r]
                   while (window is invalid) { remove s[l]; l++; }
                   best = max(best, r - l + 1)

shortest valid:    add nums[r]
                   while (window is valid) { best = min(best, r - l + 1); remove nums[l]; l++; }
```

**Rule:** this method works only if each addition or removal changes the condition in one known direction. For sums with negative numbers, use prefix sum + hashmap ([prefix-sum](../prefix-sum/)).

**Fixed-size window on a string** (28): The window always has the same length as the pattern. Try each start position where the full pattern fits. Compare one character at a time, and stop at the first difference. This simple version compares all of the window again at each position. Thus, it is O(n × m).

Faster algorithms are available (O(n + m)):
- **KMP:** After a difference, KMP uses again the part that was equal. It never moves back in the text.
- **Rabin-Karp:** It is a real sliding window. It compares hash numbers of windows. When the window moves, it updates the hash in O(1).

In real code, `haystack.indexOf(needle)` does this in one line.

---

## 3. Longest Substring Without Repeating Characters (Medium) — `0003-longest-substring-without-repeating-characters.java` · `0003-longest-substring-without-repeating-characters.py`

**Takeaway:** Move `right` to add a character. While the window has a duplicate, move `left`.

https://leetcode.com/problems/longest-substring-without-repeating-characters/

**Method ("longest valid"):** Keep the characters of the window in a set. If `s[right]` is new, add it and move `right`. If it is a duplicate, remove `s[left]`, move `left`, and examine the **same** `right` again.

**Visualization:** `s = "abcbd"`. The window is `[left, right)`. `right` is the next character to examine.

```text
step  s[right]  action                    left  right  window       longest
1     a         new: add, right++         0     1      [a]bcbd      1
2     b         new: add, right++         0     2      [ab]cbd      2
3     c         new: add, right++         0     3      [abc]bd      3
4     b         duplicate: remove a       1     3      a[bc]bd      3
5     b         duplicate: remove b       2     3      ab[c]bd      3
6     b         new: add, right++         2     4      ab[cb]d      3
7     d         new: add, right++         2     5      ab[cbd]      3
```

**Complexity:** The window moves in O(n) steps. But my `String.join` adds O(window size) in each step.

**Errors that I made:**
- `String(...)` is not Java. Use `String.valueOf(...)`.
- I wrote `lenght()`, not `length()`.
- If `while (true)` has no `break`, the `return` after the loop is an "unreachable statement".
- `HashMap<Object, Object>.get(...)` returns `Object`. You cannot return an `Object` as `int`. Also, if Java unboxes an `Integer` that is `null`, it throws `NullPointerException`.
- I started the window again from the start (`clear()`, `right = left`). This examines the same characters many times. Keep the set, and remove characters from the left.
- `s.contains(c)` examines all of the input, not only the window. Use the set.
- The end of the string also ends a window. My first versions did not compare this last window with `longest`.
- For a duplicate, remove the **left** character, not the duplicate. Test: `"abcbd"` → 3.
- These test inputs found errors: `""`, `"S"`, `"abc"`, `"au"`, `" "`, `"dvdf"`, `"abcbd"`, `"pwwkew"`.

**Improvements, in this order:**
1. Do not make a string to measure the window. Its length is `right - left` (or `stringSet.size()`).
2. Update `longest` only when the window becomes larger (the `else` branch).
3. Do not make a `String` for each character. Use `Set<Character>`. For ASCII input, a `boolean[128]` (`seen[c] = true`) is better.
4. **Move `left` directly:** store `lastSeen[c] = index + 1` in an `int[128]`. If a character repeats, set `left = Math.max(left, lastSeen[c])`. `Math.max` prevents a move of `left` to the back (`"abba"`).

## 28. Find the Index of the First Occurrence in a String (Easy) — `0028-find-the-index-of-the-first-occurrence.java` · `0028-find-the-index-of-the-first-occurrence.py`

**Takeaway:** Try each start position where the needle fits. Stop the comparison at the first difference.

https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

**Method:** Try each start `i` where the full needle fits (`i + needleLen <= haystackLen`). The inner loop compares one character at a time with `j`, and stops at the first difference. If `j` gets to `needleLen`, all characters are equal: return `i`.

**Visualization:** `haystack = "hello"`, `needle = "ll"`.

```text
i = 0:  h e l l o
        l l              j = 0: 'h' != 'l', stop
i = 1:  h e l l o
          l l            j = 0: 'e' != 'l', stop
i = 2:  h e l l o
            l l          j = 0: 'l' == 'l', j = 1: 'l' == 'l', j = 2 == needleLen: return 2
```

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
