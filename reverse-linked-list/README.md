# Reverse linked list

## General solution

Move through the list one time. Turn each `next` pointer in the opposite direction. Use three pointers. Each pointer has one function:

- `prev`: the front of the reversed part. At the start, no part is reversed. Thus, `prev` starts at `null`.
- `curr`: the node that you turn now. It starts at `head`.
- `next`: a bookmark to the remaining list. Without it, you lose the remaining list when you turn `curr`.

Each pass does four steps, **in this sequence**:

1. **Bookmark:** `next = curr.next` (before you break this link)
2. **Turn:** `curr.next = prev`
3. **Move `prev`:** `prev = curr`
4. **Move `curr`:** `curr = next`

Do the loop while `curr != null`. At the end, `prev` is the new head.

```
1 → 2 → 3

pass    bookmark   turn       prev   curr   reversed part
start   -          -          null   1      (empty)
1       2          1 → null   1      2      1
2       3          2 → 1      2      3      2 → 1
3       null       3 → 2      3      null   3 → 2 → 1
```

You do not need a dummy node. `prev = null` is already the end of the reversed list.

The same 4 steps are also in 92 Reverse Linked List II, 24 Swap Nodes in Pairs, 25 Reverse Nodes in k-Group, and 234 Palindrome Linked List (reverse the second half).

---

## 206. Reverse Linked List (Easy) — `0206-reverse-linked-list.java` · `0206-reverse-linked-list.py`

https://leetcode.com/problems/reverse-linked-list/

**Method:** Do the 4 steps above.

**Complexity:** O(n) time, O(1) space.

**Errors that I made:**
- **A dummy node in front:** The loop turned it like a real node. Thus, a `0` was at the end of the list, and `return dummy.next` returned the incorrect node. `prev = null` already does the function of the dummy node.
- `curr` started at `dummy.next` before I set `dummy.next`. Thus, `curr` was `null`, and `curr.next = prev` threw `NullPointerException`.
- `curr` and `next` started on the same node. Thus, the first turn removed the only link to node 2.
- **The bookmark at the bottom of the loop** (`next = next.next`): On the last pass, `next` is `null`, and Java throws `NullPointerException`. Then I added the check `if (next.next != null)`. With this check, `next` and `curr` never became `null`. The result was an infinite loop that went back into the reversed part. The correct solution is the sequence: do the bookmark first, immediately after the `while` examines `curr != null`.
- `while (next.next != null)` stopped two nodes too early, and it caused a crash on one node. Do the loop while `curr != null`.
- I returned `curr`, not `prev`. At the end, `curr` is always `null`.
- **Test inputs:** `[1, 2, 3, 4, 5]`, `[1, 2]`, `[1]`, `[]`.

I solved this problem again from an empty editor two days later. The first try was correct.

**Improvements:** Change the name `nextHead` to `next` or `nextNode`. It is the next node, not a head.

**Next step:** Write the recursive version (the LeetCode follow-up). Weak hint: A recursive call reverses all nodes after `head`. After this call, which node does `head.next` point to?
