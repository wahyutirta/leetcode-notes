# Linked list two pointers

## General solution

A linked list gives you only `head`. You do not get the length or an index, and you cannot go back. Two pointers on the same list find a position in one pass:

- **Fixed gap** (k-th node from the end): Move the front pointer forward first. Then move the two pointers one step at a time. When the front pointer gets to `null`, the back pointer is at a fixed distance from the end.
- **Different speeds** (middle, cycles): `slow` moves 1 step, and `fast` moves 2 steps. When `fast` gets to the end, `slow` is at the middle. If the two pointers meet, the list has a cycle.

To remove a node, stand on the node **before** it. `curr.next = curr.next.next` skips one node. No node is before the head. Thus, put a **dummy node** in front of the head:

```java
ListNode dummy = new ListNode(0);
dummy.next = head;
// ... start the pointers at dummy ...
return dummy.next;   // the head can be different now
```

To remove the n-th node from the end, the back pointer must stop one node **before** the target. Thus, it stays `n + 1` steps behind the front pointer:

```
n = 2, remove 4

dummy → 1 → 2 → 3 → 4 → 5 → null
                ↑                ↑
              curr             front
                |--1--|--2--|--3--|      n + 1 = 3 steps
```

The same family: 876 Middle of the Linked List, 141 / 142 Linked List Cycle, 61 Rotate List, 160 Intersection of Two Linked Lists, 234 Palindrome Linked List (find the middle first).

---

## 19. Remove Nth Node From End of List (Medium) — `0019-remove-nth-node-from-end-of-list.java` · `0019-remove-nth-node-from-end-of-list.py`

https://leetcode.com/problems/remove-nth-node-from-end-of-list/

**The meaning of `n`:** Count from the end. The last node is number 1. In `[1, 2, 3, 4, 5]` with `n = 2`, `5` is number 1 and `4` is number 2 from the end. The result is `[1, 2, 3, 5]`. From the front, the target is node number `length − n + 1`.

**Method (my version, one pass with a counter):** `curr` and `nextNode` start at a dummy node. `nextNode` moves to the end. `gapToMove` counts the distance between the two pointers. When the gap becomes larger than `n + 1`, `curr` also moves. When `nextNode` is `null`, `curr` is immediately before the target: `curr.next = curr.next.next`.

**Complexity:** O(n) time in one pass, O(1) space. Another method counts the length first, and then moves through the list again. This method is also O(n), but it uses two passes.

**Errors that I made:**
- **The gap was too small by one:** `curr` stopped on `4` and removed `5`. It must stop on `3`, the node before the target. Thus, the gap is `n + 1`, not `n`.
- **The counter started at 1** when the two pointers were on the same node (a gap of 0). Thus, all comparisons were incorrect by one. Start counters at the real value (`0`). Then `n + 1` has its real meaning.
- **Removal of the head:** `[1]` with `n = 1` caused a crash, because `curr.next` was `null`. `[1, 2]` with `n = 2` removed `2`, not `1`. No node is before the head. Thus, use a dummy node. (Problem 206 does not need a dummy node, but this problem needs it.)
- **Test inputs:** `[1, 2, 3, 4, 5]` n=2 → `[1, 2, 3, 5]`; `[1]` n=1 → `[]`; `[1, 2]` n=1 → `[1]`; `[1, 2]` n=2 → `[2]`.

**Improvements:**
- The loop stops only when `nextNode` is `null`. Thus, you can move the `if (nextNode == null)` block after the loop.
- `toRemove != null` is always true, because LeetCode makes sure that `1 ≤ n ≤ length`.
- Remove the `prev` line that is a comment.
- A version without a counter: Move `nextNode` forward `n + 1` times in a separate loop. Then move the two pointers together until `nextNode` is `null`.
