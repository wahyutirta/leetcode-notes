# Reverse linked list

## General solution

Walk the list once and turn every `next` pointer around. Use three pointers, each with one job:

- `prev`: the front of the part that's already reversed. Nothing is reversed yet, so it starts at `null`.
- `curr`: the node being flipped now. Starts at `head`.
- `next`: a bookmark to the rest of the list, so it isn't lost when `curr` is flipped.

Every pass does four steps, **in this order**:

1. **Bookmark:** `next = curr.next` (before breaking that link)
2. **Flip:** `curr.next = prev`
3. **Move `prev`:** `prev = curr`
4. **Move `curr`:** `curr = next`

Loop while `curr != null`. At the end, `prev` is the new head.

```
1 → 2 → 3

pass    bookmark   flip       prev   curr   reversed so far
start   -          -          null   1      (empty)
1       2          1 → null   1      2      1
2       3          2 → 1      2      3      2 → 1
3       null       3 → 2      3      null   3 → 2 → 1
```

No dummy node: `prev = null` already is the end of the reversed list.

The same 4 steps are inside 92 Reverse Linked List II, 24 Swap Nodes in Pairs, 25 Reverse Nodes in k-Group, and 234 Palindrome Linked List (reverse the second half).

---

## 206. Reverse Linked List (Easy) — `0206-reverse-linked-list.java` · `0206-reverse-linked-list.py`

https://leetcode.com/problems/reverse-linked-list/

**Idea:** the 4 steps above.

**Complexity:** O(n) time, O(1) space.

**Traps I hit:**
- **A dummy node in front:** it got flipped like a real node, so a `0` ended up at the end of the list, and `return dummy.next` returned the wrong node. `prev = null` already does the dummy's job.
- `curr` started at `dummy.next` before `dummy.next` was set, so it was `null` → `NullPointerException` on `curr.next = prev`.
- `curr` and `next` started on the same node, so the first flip destroyed the only link to node 2.
- **Bookmark at the bottom of the loop** (`next = next.next`): on the last pass `next` is `null` → `NullPointerException`. Guarding it with `if (next.next != null)` meant `next`, and so `curr`, could never become `null` → an infinite loop that walked back into the reversed part. The real fix is the order: bookmark first, right after the `while` has checked `curr != null`.
- `while (next.next != null)` stopped two nodes early and crashed on a single node. Loop while `curr != null`.
- Returned `curr` (always `null` at the end) instead of `prev`.
- **Test inputs:** `[1, 2, 3, 4, 5]`, `[1, 2]`, `[1]`, `[]`.

Re-solved from a blank editor two days later: correct on the first try.

**Possible improvement:** rename `nextHead` to `next` or `nextNode`: it's the next node, not a head.

**Next:** the recursive version (LeetCode's follow-up). Weak hint: once a recursive call has reversed everything after `head`, which node does `head.next` still point to?
