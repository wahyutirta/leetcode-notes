# Remove in place

## General solution

**Read and write pointers** (also known as fast and slow pointers):
- `j` **reads** all elements.
- `i` is the position for the **next value that you keep**.
- If you keep `nums[j]`, write it at `i`, then move `i`.
- At the end, the kept values are at the start of the array. LeetCode examines only the first `k` positions.

"In place" means: change the array that you received. `nums = result;` in the method changes only your local variable. It does not change the array of the caller.

**What `i` points to sets the return value:**
- "Write, then move": `i` is the **next empty position**. Return `i`.
- "Move, then write": `i` is the **last full position**. Return `i + 1`.

**One template for the two problems** ("write, then move", return `i`):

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

This is O(n) time and O(1) space. The same template works for 283 Move Zeroes and 80 Remove Duplicates II.

---

## 26. Remove Duplicates from Sorted Array (Easy) — `0026-remove-duplicates-from-sorted-array.java` · `0026-remove-duplicates-from-sorted-array.py`

https://leetcode.com/problems/remove-duplicates-from-sorted-array/

**Method (my version, "move, then write"):** `i` is the index of the last unique value that you keep. The array is sorted, thus duplicates are adjacent. A value is new if it is not equal to `nums[i]`. Return `i + 1`.

**Errors that I made:**
- I counted with a `HashSet`, but I did not write into `nums`.
- I compared with the **empty** position. A new `int[]` contains only `0` values. Compare with the last value that you kept.
- I wrote at `i` before I moved `i`. This wrote over a value that I had to keep. In this version, move first, then write.
- `i` is an index. The count is `i + 1`.
- If there are no duplicates, `nums[i] = nums[j]` copies a value onto itself (`i == j`). This is correct.

## 27. Remove Element (Easy) — `0027-remove-element.java` · `0027-remove-element.py`

https://leetcode.com/problems/remove-element/

**Method (my version, swap):** `i` is the next position to fill. If `nums[i]` is `val`, `j` finds the next value that is not `val`. Then the code swaps that value into position `i`. Return `i`.

**Errors that I made:**
- My counter increased only on swaps. Thus, it did not count the values that were already in the correct position, for example the first `0, 1`. `i` is the correct count.
- LeetCode accepts the kept values in **all** orders.
