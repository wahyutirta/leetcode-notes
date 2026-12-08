# Remove in place

## General solution

**Read/write pointers** (also called fast/slow):
- `j` **reads** every element
- `i` marks **where the next kept value goes**
- when `nums[j]` should be kept: write it at `i`, then move `i`
- at the end, the kept values are at the front, and LeetCode only checks the first `k` positions

"In place" means: change the array you were given. `nums = result;` inside the method only changes your local variable, not the caller's array.

**What `i` means decides the return value:**
- "write, then move" → `i` is the **next empty slot** → return `i`
- "move, then write" → `i` is the **last filled slot** → return `i + 1`

**One template for both problems** ("write, then move", return `i`):

```java
// 27. Remove Element: keep values that are not val
int i = 0;                              // nothing kept yet
for (int j = 0; j < nums.length; j++) {
    if (nums[j] != val) {
        nums[i] = nums[j];
        i++;
    }
}
return i;
```

```java
// 26. Remove Duplicates: keep values different from the last kept one
int i = 1;                              // nums[0] is always kept
for (int j = 1; j < nums.length; j++) {
    if (nums[j] != nums[i - 1]) {
        nums[i] = nums[j];
        i++;
    }
}
return i;
```

O(n) time, O(1) space. The same template works for 283 Move Zeroes and 80 Remove Duplicates II.

---

## 26. Remove Duplicates from Sorted Array (Easy) — `0026-remove-duplicates-from-sorted-array.java`

https://leetcode.com/problems/remove-duplicates-from-sorted-array/

**Idea (my version, "move, then write"):** `i` = index of the last unique value kept. The array is sorted, so duplicates are next to each other: a value is new when it differs from `nums[i]`. Return `i + 1`.

**Traps I hit:**
- Counted with a `HashSet` but never wrote into `nums`.
- Compared with the **empty** slot (a new `int[]` is full of `0`s) instead of the last kept value.
- Wrote at `i` before moving → overwrote the value I wanted to keep. Here: move first, then write.
- `i` is an index, so the count is `i + 1`.
- With no duplicates, `nums[i] = nums[j]` copies a value onto itself (`i == j`). That's fine.

## 27. Remove Element (Easy) — `0027-remove-element.java`

https://leetcode.com/problems/remove-element/

**Idea (my version, swap):** `i` = next slot to fill. When `nums[i]` is `val`, `j` searches for the next value that is not `val` and swaps it into `i`. Return `i`.

**Traps I hit:**
- My counter only went up on swaps, so values already in place (like the leading `0, 1`) were never counted. `i` is the right count.
- LeetCode accepts the kept values in **any order**.
