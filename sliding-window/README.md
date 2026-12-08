# Sliding window

## General solution

For a **contiguous** part of an array or string (subarray / substring), usually "longest", "shortest", or "how many":

- `right` moves right and **adds** an element to the window
- `left` moves right and **removes** an element from the window
- both only move forward, so each element is added once and removed once → **O(n)** instead of checking every substring

Three shapes:

```
fixed size k:      add nums[r]; if r >= k, remove nums[r - k]; check the answer

longest valid:     add s[r]
                   while (window is invalid) { remove s[l]; l++; }
                   best = max(best, r - l + 1)

shortest valid:    add nums[r]
                   while (window is valid) { best = min(best, r - l + 1); remove nums[l]; l++; }
```

**Rule:** it only works if adding or removing an element changes the condition in one predictable direction. For sums with negative numbers, use prefix sum + hashmap instead.

---

## 3. Longest Substring Without Repeating Characters (Medium) — `0003-longest-substring-without-repeating-characters.java`

https://leetcode.com/problems/longest-substring-without-repeating-characters/

**Idea ("longest valid"):** keep a set of the characters in the window.
- new character → add it, move `right`
- duplicate → remove `s[left]`, move `left`, and check the **same** `right` again

**Complexity:** the window moves in O(n) steps, but my `String.join` on every step costs O(window size) more each time.

**Traps I hit:**
- `String(...)` is not Java → `String.valueOf(...)`. `lenght()` typo.
- `while (true)` with no `break` → "unreachable statement" for the `return` after it.
- `HashMap<Object, Object>.get(...)` returns `Object`, which can't be returned as `int`. And unboxing a `null` `Integer` throws `NullPointerException`.
- Restarting the window from scratch (`clear()`, `right = left`) re-checks characters again and again. Keep the set and shrink from the left instead.
- `s.contains(c)` checks the whole input, not the window → use the set.
- Reaching the end of the string also ends a window: my early versions threw it away without comparing it with `longest`.
- On a duplicate, remove the **left** character, not the duplicate itself (test: `"abcbd"` → 3).
- Test inputs that caught bugs: `""`, `"S"`, `"abc"`, `"au"`, `" "`, `"dvdf"`, `"abcbd"`, `"pwwkew"`.

**Possible improvements, in order:**
1. Don't build a string to measure the window: its length is `right - left` (or `stringSet.size()`).
2. Only update `longest` when the window **grows** (the `else` branch).
3. No `String` per character: `Set<Character>`, or even better a `boolean[128]` (`seen[c] = true`) for ASCII input.
4. **Jump `left`:** store `lastSeen[c] = index + 1` in an `int[128]`; on a repeat, `left = Math.max(left, lastSeen[c])`. `Math.max` stops `left` from moving backwards (`"abba"`).
