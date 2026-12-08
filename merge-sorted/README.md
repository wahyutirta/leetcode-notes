# Merge sorted

## General solution

Walk two sorted inputs at the same time, with one pointer each. At every step, take the **smaller** front value and move only that pointer. When one input runs out, keep taking from the other. This visits everything in sorted order in O(n + m).

---

## 4. Median of Two Sorted Arrays (Hard) — `0004-median-of-two-sorted-arrays.java`

https://leetcode.com/problems/median-of-two-sorted-arrays/

**Idea:** merge-walk, but do not store the merged array. Keep only the last two values picked (`prev`, `curr`) and take `length / 2 + 1` steps.
- odd length → `curr`
- even length → `(prev + curr) / 2.0`

**Complexity:** O(m + n) time, O(1) space.

**Traps I hit:**
- Moving the pointer of the **bigger** value. Move the smaller one.
- Two `if` blocks that could both run → two steps per loop. Exactly one pointer must move each step.
- Reading `nums1[pos1] + nums2[pos2]` at the end: the two middle values can both come from the **same** array, and a pointer can be past the end (`[1, 2]` + `[3, 4]` crashes). Save the values **while** walking.
- `(a + b) / 2` with `int`s loses the `.5` → divide as `double`.
- Odd length: do not average.

**Next:** LeetCode asks for O(log(m + n)). Binary search a **cut** in the shorter array so the two left parts hold half of all numbers. The cut is right when `L1 ≤ R2` and `L2 ≤ R1`. Use `Integer.MIN_VALUE` / `MAX_VALUE` when a side of a cut is empty. Odd total → `max(L1, L2)`; even → `(max(L1, L2) + min(R1, R2)) / 2.0`.

## 21. Merge Two Sorted Lists (Easy) — `0021-merge-two-sorted-lists.java`

https://leetcode.com/problems/merge-two-sorted-lists/

**Idea:** pick the smaller node, link it after the result's tail, then move that list's pointer.

**Complexity:** O(n + m) time, O(1) space (the existing nodes are relinked).

**Traps I hit:**
- **Order matters:** link first (`tail.next = node; tail = node;`), **then** move the list pointer. Moving first skips the chosen node and can make a node point to **itself** → infinite loop.

**Possible improvements:**
- **Dummy node:** start the result with a fake node (`ListNode dummy = new ListNode(0); tail = dummy;`). `tail` is never `null`, so all the `headResult == null` branches go away. Return `dummy.next`.
- When one list runs out, the rest of the other list is already linked: attach it in one line instead of one node at a time.
- `else if (b <= a)` after `if (a <= b)` can be just `else`.
- With both changes, the method is about 10 lines.
