# Linked list two pointers

## General solution

With a linked list you only get `head`: no length, no index, no way back. Two pointers walking the same list find a position in one pass:

- **Fixed gap** (k-th from the end): move the front pointer ahead first, then move both one step at a time. When the front reaches `null`, the back pointer is a fixed distance from the end.
- **Different speeds** (middle, cycles): `slow` moves 1, `fast` moves 2. When `fast` reaches the end, `slow` is in the middle. If they ever meet, there's a cycle.

To remove a node, stand on the node **before** it: `curr.next = curr.next.next` skips one node. The head has no node before it, so put a **dummy node** in front:

```java
ListNode dummy = new ListNode(0);
dummy.next = head;
// ... start the pointers at dummy ...
return dummy.next;   // the head may have changed
```

For "remove the n-th from the end", the back pointer must stop one **before** the target, so it stays `n + 1` steps behind the front:

```
n = 2, remove 4

dummy → 1 → 2 → 3 → 4 → 5 → null
                ↑                ↑
              curr             front
                |--1--|--2--|--3--|      n + 1 = 3 steps
```

Same family: 876 Middle of the Linked List, 141 / 142 Linked List Cycle, 61 Rotate List, 160 Intersection of Two Linked Lists, 234 Palindrome Linked List (find the middle first).

---

## 19. Remove Nth Node From End of List (Medium) — `0019-remove-nth-node-from-end-of-list.java` · `0019-remove-nth-node-from-end-of-list.py`

https://leetcode.com/problems/remove-nth-node-from-end-of-list/

**What `n` means:** count from the end, starting at 1. In `[1, 2, 3, 4, 5]` with `n = 2`, `5` is 1st and `4` is 2nd from the end → `[1, 2, 3, 5]`. From the front, it's node number `length − n + 1`.

**Idea (my version, one pass with a counter):** `curr` and `nextNode` start at a dummy. `nextNode` walks to the end, and `gapToMove` counts how far ahead it is. Once the gap would grow past `n + 1`, `curr` moves too. When `nextNode` is `null`, `curr` is right before the target: `curr.next = curr.next.next`.

**Complexity:** O(n) time in one pass, O(1) space. (Counting the length first and then walking again is also O(n), in two passes.)

**Traps I hit:**
- **Gap one too small:** `curr` stopped on `4` and removed `5`. It must stop on `3`, the node before the target, so the gap is `n + 1`, not `n`.
- **Counter started at 1** while both pointers were on the same node (a gap of 0), so every comparison was off by one. Start counters at the real value (`0`); then `n + 1` means what it says.
- **Removing the head:** `[1]` with `n = 1` crashed (`curr.next` was `null`), and `[1, 2]` with `n = 2` removed `2` instead of `1`. Nothing stands before the head → dummy node. (Unlike 206, here the dummy is needed.)
- **Test inputs:** `[1, 2, 3, 4, 5]` n=2 → `[1, 2, 3, 5]`; `[1]` n=1 → `[]`; `[1, 2]` n=1 → `[1]`; `[1, 2]` n=2 → `[2]`.

**Possible improvements:**
- The loop only ends when `nextNode` is `null`, so the `if (nextNode == null)` block can move after the loop.
- `toRemove != null` is never false: LeetCode guarantees `1 ≤ n ≤ length`.
- Delete the commented-out `prev` line.
- No counter: move `nextNode` ahead `n + 1` times in its own loop, then move both together until `nextNode` is `null`.
