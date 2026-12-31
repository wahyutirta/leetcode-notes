# Two pointers

**Template:** [Template D: two pointers](../TEMPLATES.md#template-d-two-pointers) for 4, 11, 26 and 27. **Cards:** [Two pointers](../CARDS.md#two-pointers).

## Tips

**Give each pointer one function. Move each pointer in one direction only. Then each pointer passes each element one time, and the time is O(n).**

| The question | Do this |
|---|---|
| Find a pair, or the widest range (11, and 15, 16, 18 in sums) | Start the pointers at the two ends. Move the pointer that cannot be part of a better result. In 11, move the pointer of the shorter line. |
| Remove values in place (26, 27) | `j` reads all values. `i` is the position for the next value that you keep. "Write, then move" returns `i`. "Move, then write" returns `i + 1`. |
| Use two sorted inputs together (4) | Use one pointer for each input. Take the smaller value, and move only that pointer. |

## General solution

Two indices move through the data. Each pointer has one function. Each pointer moves in one direction only. Thus, each pointer passes each element only one time. The time is O(n), or O(n + m) for two inputs.

| Type | How the pointers move | Problems |
|---|---|---|
| From the two ends | `l = 0` and `r = n − 1` move toward each other. | 11, and 3Sum, 3Sum Closest, 4Sum (in [sums](../sums/)) |
| Read and write | `j` reads all values. `i` is the position for the next value that you keep. | 26, 27 |
| Expand from the center | `left` and `right` start at a center and move out. | 5 (in [palindrome](../palindrome/)) |
| Merge walk | One pointer for each sorted input. Take the smaller value. | 4, and 21 in [linked-list](../linked-list/) |

**From the two ends** (11): Start with the widest range. In each step, move the pointer that cannot be part of a better answer. For sums, sort the data first. Then the sum tells which pointer to move (3Sum, in [sums](../sums/)). In 11, the data is not sorted. Move the pointer of the shorter line.

**Read and write pointers** (26, 27), also known as fast and slow pointers:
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

**Expand from the center:** `left` and `right` start at a center, and they move out while the two sides are equal. 5 Longest Palindromic Substring uses this method. It is in [palindrome](../palindrome/).

**Merge walk** (4): Use one pointer for each of the two sorted inputs. At each step, take the **smaller** front value, and move only that pointer. When one input is empty, take all the other values from the other input. This gives all values in sorted order in O(n + m). 21 Merge Two Sorted Lists does the same walk on two linked lists. It is in [linked-list](../linked-list/).

---

## 4. Median of Two Sorted Arrays (Hard) — `0004-median-of-two-sorted-arrays.java` · `0004-median-of-two-sorted-arrays.py`

**Takeaway:** Do the merge walk to the middle. Keep only the last two values: `prev` and `curr`.

https://leetcode.com/problems/median-of-two-sorted-arrays/

**Method:** Do a merge walk, but do not store the merged array. Keep only the last two values that you took (`prev`, `curr`), and stop after `length / 2 + 1` steps. Then `curr` is the middle value (for an even length, the second middle value), and `prev` is the value before it.
- Odd length: the result is `curr`.
- Even length: the result is `(prev + curr) / 2.0`.

**Visualization:** `nums1 = [1, 3]`, `nums2 = [2, 4]`. The length is 4 (even). Thus, do `4 / 2 + 1 = 3` steps.

```text
step  nums1Pos  nums2Pos  compare                       take  prev  curr
1     0         0         nums1[0] = 1 <= nums2[0] = 2  1     0     1
2     1         0         nums1[1] = 3 >  nums2[0] = 2  2     1     2
3     1         1         nums1[1] = 3 <= nums2[1] = 4  3     2     3
result: (prev + curr) / 2.0 = (2 + 3) / 2.0 = 2.5
```

**Complexity:** O(m + n) time, O(1) space.

**Errors that I made:**
- I moved the pointer of the **larger** value. Move the pointer of the smaller value.
- Two `if` blocks can both run. Then one loop does two steps. Make sure that exactly one pointer moves in each step.
- At the end, I read `nums1[pos1] + nums2[pos2]`. This is not correct, because the two middle values can come from the **same** array. Also, a pointer can be after the end: `[1, 2]` + `[3, 4]` causes a crash. Save the values **during** the walk.
- `(a + b) / 2` with `int` values removes the `.5`. Divide as `double`.
- For an odd length, do not calculate the average.

**Next step:** LeetCode asks for O(log(m + n)). Use a binary search to find a **cut** in the shorter array. The two left parts must hold half of all the numbers. The cut is correct when `L1 ≤ R2` and `L2 ≤ R1`. If one side of a cut is empty, use `Integer.MIN_VALUE` or `Integer.MAX_VALUE`. For an odd total, the result is `max(L1, L2)`. For an even total, the result is `(max(L1, L2) + min(R1, R2)) / 2.0`.

## 11. Container With Most Water (Medium) — `0011-container-with-most-water.java` · `0011-container-with-most-water.py`

**Takeaway:** Start with the widest container. Then move the pointer of the shorter line.

https://leetcode.com/problems/container-with-most-water/

**Source:** This is **not** my solution. Claude wrote it, and I only read the proof. I must write it again myself (see "Problems to do again").

**Method:** Start with the widest container: `left = 0`, `right = n − 1`. The water is `min(height[left], height[right]) × (right − left)`. Record the largest value. Then move the pointer of the **shorter** line one step to the center. Stop when the two pointers meet.

**Why you can remove the shorter line:** Let `height[left] < height[right]`. Each other container with line `left` uses a line between `left` and `right`. That container is narrower, and its height is still not more than `height[left]`. Thus, it cannot hold more water than the current container. Line `left` cannot be part of a better answer. If the two lines have the same height, you can move either pointer.

**Visualization:** `height = [1, 8, 6, 2, 5, 4, 8, 3, 7]`.

```text
left  right  heights  water          best  move
0     8      1, 7     1 × 8 = 8      8     left (1 < 7)
1     8      8, 7     7 × 7 = 49     49    right (7 < 8)
1     7      8, 3     3 × 6 = 18     49    right
1     6      8, 8     8 × 5 = 40     49    right (same height: either pointer)
1     5      8, 4     4 × 4 = 16     49    right
1     4      8, 5     5 × 3 = 15     49    right
1     3      8, 2     2 × 2 = 4      49    right
1     2      8, 6     6 × 1 = 6      49    right
left = right: stop. Result: 49.
```

**Complexity:** O(n) time, O(1) space. Each step moves one pointer. Thus, the pointers meet after n − 1 steps.

**My first idea:** Examine all pairs with two loops. This is O(n²). With n up to 10⁵, it is too slow.

**Next step:** Write the solution again myself, from an empty editor. Then try 42 Trapping Rain Water. It also moves the pointer of the shorter side.

## 26. Remove Duplicates from Sorted Array (Easy) — `0026-remove-duplicates-from-sorted-array.java` · `0026-remove-duplicates-from-sorted-array.py`

**Takeaway:** `i` is the last value that you keep. Write a value only if it is not equal to `nums[i]`.

https://leetcode.com/problems/remove-duplicates-from-sorted-array/

**Method (my version, "move, then write"):** `i` is the index of the last unique value that you keep. The array is sorted, thus duplicates are adjacent, and a value is new only if it is not equal to `nums[i]`. For a new value, move `i`, then write the value at `i`. At the end, return `i + 1`.

**Visualization:** `nums = [0, 0, 1, 1, 2]`.

```text
i  j  nums[j] vs nums[i]  action                    nums
0  0  0 == 0              same: j++                 [0, 0, 1, 1, 2]
0  1  0 == 0              same: j++                 [0, 0, 1, 1, 2]
0  2  1 != 0              new: i++, nums[1] = 1     [0, 1, 1, 1, 2]
1  2  1 == 1              same: j++                 [0, 1, 1, 1, 2]
1  3  1 == 1              same: j++                 [0, 1, 1, 1, 2]
1  4  2 != 1              new: i++, nums[2] = 2     [0, 1, 2, 1, 2]
2  4  2 == 2              same: j++                 [0, 1, 2, 1, 2]
j == 5: stop. Return i + 1 = 3. The first 3 values are [0, 1, 2].
```

**Complexity:** O(n) time, O(1) space.

**Errors that I made:**
- I counted with a `HashSet`, but I did not write into `nums`.
- I compared with the **empty** position. A new `int[]` contains only `0` values. Compare with the last value that you kept.
- I wrote at `i` before I moved `i`. This wrote over a value that I had to keep. In this version, move first, then write.
- `i` is an index. The count is `i + 1`.
- If there are no duplicates, `nums[i] = nums[j]` copies a value onto itself (`i == j`). This is correct.

## 27. Remove Element (Easy) — `0027-remove-element.java` · `0027-remove-element.py`

**Takeaway:** `i` is the next position to fill. Put each value that is not `val` into position `i`.

https://leetcode.com/problems/remove-element/

**Method (my version, swap):** `i` is the next position to fill. If `nums[i]` is `val`, `j` finds the next value that is not `val`, and the code swaps that value into position `i`. At the end, `i` is the number of values that you keep.

**Visualization:** `nums = [3, 2, 2, 3]`, `val = 3`.

```text
i  j  nums[i]  nums[j]  action                     nums
0  0  3        3        nums[j] is val: j++        [3, 2, 2, 3]
0  1  3        2        swap nums[0], nums[1]; i++ [2, 3, 2, 3]
1  1  3        3        nums[j] is val: j++        [2, 3, 2, 3]
1  2  3        2        swap nums[1], nums[2]; i++ [2, 2, 3, 3]
2  2  3        3        nums[j] is val: j++        [2, 2, 3, 3]
2  3  3        3        nums[j] is val: j++        [2, 2, 3, 3]
j == 4: stop. Return i = 2. The first 2 values are [2, 2].
```

**Complexity:** O(n) time, O(1) space.

**Errors that I made:**
- My counter increased only on swaps. Thus, it did not count the values that were already in the correct position, for example the first `0, 1`. `i` is the correct count.
- LeetCode accepts the kept values in **all** orders.
