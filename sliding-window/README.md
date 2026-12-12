# Sliding window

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

**Rule:** this method works only if each addition or removal changes the condition in one known direction. For sums with negative numbers, use prefix sum + hashmap.

---

## 3. Longest Substring Without Repeating Characters (Medium) — `0003-longest-substring-without-repeating-characters.java` · `0003-longest-substring-without-repeating-characters.py`

https://leetcode.com/problems/longest-substring-without-repeating-characters/

**Method ("longest valid"):** Keep a set of the characters in the window.
- New character: add it, and move `right`.
- Duplicate: remove `s[left]`, move `left`, and examine the **same** `right` again.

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
