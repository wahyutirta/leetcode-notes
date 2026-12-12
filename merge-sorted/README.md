# Merge sorted

## General solution

Use one pointer for each of the two sorted inputs. At each step, take the **smaller** front value, and move only that pointer. When one input is empty, take all the other values from the other input. This gives all values in sorted order in O(n + m).

---

## 4. Median of Two Sorted Arrays (Hard) — `0004-median-of-two-sorted-arrays.java` · `0004-median-of-two-sorted-arrays.py`

https://leetcode.com/problems/median-of-two-sorted-arrays/

**Method:** Do a merge walk, but do not store the merged array. Keep only the last two values that you took (`prev`, `curr`). Do `length / 2 + 1` steps.
- Odd length: the result is `curr`.
- Even length: the result is `(prev + curr) / 2.0`.

**Complexity:** O(m + n) time, O(1) space.

**Errors that I made:**
- I moved the pointer of the **larger** value. Move the pointer of the smaller value.
- Two `if` blocks can both run. Then one loop does two steps. Make sure that exactly one pointer moves in each step.
- At the end, I read `nums1[pos1] + nums2[pos2]`. This is not correct, because the two middle values can come from the **same** array. Also, a pointer can be after the end: `[1, 2]` + `[3, 4]` causes a crash. Save the values **during** the walk.
- `(a + b) / 2` with `int` values removes the `.5`. Divide as `double`.
- For an odd length, do not calculate the average.

**Next step:** LeetCode asks for O(log(m + n)). Use a binary search to find a **cut** in the shorter array. The two left parts must hold half of all the numbers. The cut is correct when `L1 ≤ R2` and `L2 ≤ R1`. If one side of a cut is empty, use `Integer.MIN_VALUE` or `Integer.MAX_VALUE`. For an odd total, the result is `max(L1, L2)`. For an even total, the result is `(max(L1, L2) + min(R1, R2)) / 2.0`.

## 21. Merge Two Sorted Lists (Easy) — `0021-merge-two-sorted-lists.java` · `0021-merge-two-sorted-lists.py`

https://leetcode.com/problems/merge-two-sorted-lists/

**Method:** Select the smaller node. Connect it after the tail of the result. Then move the pointer of that list.

**Complexity:** O(n + m) time, O(1) space. The method uses the nodes that exist again. It does not make new nodes.

**Errors that I made:**
- **The order is important.** First, connect the node: `tail.next = node; tail = node;`. **Then** move the list pointer. If you move the pointer first, the method does not use the selected node. Also, a node can point to **itself**, and the result is an infinite loop.

**Improvements:**
- **Dummy node:** Start the result with an empty node: `ListNode dummy = new ListNode(0); tail = dummy;`. Then `tail` is never `null`, and you do not need the `headResult == null` branches. Return `dummy.next`.
- When one list is empty, the nodes that remain in the other list are already connected. Connect them with one line. Do not connect them one node at a time.
- After `if (a <= b)`, you can replace `else if (b <= a)` with `else`.
- With these two changes, the method has approximately 10 lines.
