# Linked list

**Template:** [Template I: linked list](../TEMPLATES.md#template-i-linked-list) for 2, 19, 21 and 206. **Cards:** [Linked list](../CARDS.md#linked-list).

## Tips

**Save the next node before you change a link. Put a dummy node in front of the head.**

| The question | Do this |
|---|---|
| Reverse the list (206) | Bookmark `next`. Turn `curr.next = prev`. Move `prev`. Move `curr`. Return `prev`. |
| Remove the n-th node from the end (19) | Start two pointers at a dummy node. Keep a gap of `n + 1` between them. |
| Merge or add two lists (21, 2) | Use one pointer for each list. Continue while one list has nodes. In 2, also continue while the carry is not 0. |
| Find the middle or a cycle | `slow` moves 1 step, and `fast` moves 2 steps. |

## General solution

A linked list gives you only `head`. You do not get the length or an index, and you cannot go back. The problems in this family use the same five rules.

**1. The order of pointer updates is important.** Before you change `curr.next`, save the node that it points to. Before you move a pointer away from a node, connect that node. If the order is not correct, you lose the remaining list, or a node points to itself. (206: do the bookmark first. 21: connect the node, then move the pointer.)

**2. Dummy node.** Put a dummy node in front of `head`, or use a dummy node as the start of a new list. Then the first node needs no special case, and you can also remove the head. At the end, return `dummy.next`.

```java
ListNode dummy = new ListNode(0);
dummy.next = head;   // for a new list: ListNode tail = dummy;
// ... start the pointers at dummy ...
return dummy.next;   // the head can be different now
```

To remove a node, stand on the node **before** it. `curr.next = curr.next.next` skips one node. No node is before the head. The dummy node is that node. (19 needs a dummy node. 2 and 21 become shorter with a dummy node. 206 does not need one.)

**3. Walk two lists at the same time.** Use one pointer for each list. Continue while **one of the lists** has nodes. When one list is empty, use only the other list.
- Merge (21): take the smaller node, and move only that pointer.
- Add (2): add the two digits and the carry. Continue also while the carry is not 0. The carry rules are in [math-and-simulation](../math-and-simulation/).
- 4 Median does the same merge walk on two arrays. It is in [two-pointers](../two-pointers/).

**4. Reverse** (206). Move through the list one time. Turn each `next` pointer in the opposite direction. Use three pointers. Each pointer has one function:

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

**5. Two pointers on one list** (19). Two pointers on the same list find a position in one pass:

- **Fixed gap** (k-th node from the end): Move the front pointer forward first. Then move the two pointers one step at a time. When the front pointer gets to `null`, the back pointer is at a fixed distance from the end.
- **Different speeds** (middle, cycles): `slow` moves 1 step, and `fast` moves 2 steps. When `fast` gets to the end, `slow` is at the middle. If the two pointers meet, the list has a cycle.

To remove the n-th node from the end, the back pointer must stop one node **before** the target. Thus, it stays `n + 1` steps behind the front pointer:

```
n = 2, remove 4

dummy → 1 → 2 → 3 → 4 → 5 → null
                ↑                ↑
              curr             front
                |--1--|--2--|--3--|      n + 1 = 3 steps
```

Other problems with two pointers on one list: 876 Middle of the Linked List, 141 / 142 Linked List Cycle, 61 Rotate List, 160 Intersection of Two Linked Lists, 234 Palindrome Linked List (find the middle first).

---

## 2. Add Two Numbers (Medium) — `0002-add-two-numbers.java` · `0002-add-two-numbers.py`

**Takeaway:** Add one digit at a time, with a carry. Continue while one list has nodes or the carry is not 0.

https://leetcode.com/problems/add-two-numbers/

**Method:** The lists store the digits in **reverse** order: `342` is `2 → 4 → 3`. Thus, the head is the ones digit, and column addition also starts at the ones digit. Read the two lists from the head, add the two digits and the carry, and make the result during the walk.

**Visualization:** `l1 = 2 → 4 → 3` (342), `l2 = 5 → 6 → 4` (465).

```text
step  l1  l2  carry in  sum  digit (sum % 10)  carry out (sum / 10)  result
1     2   5   0         7    7                 0                     7
2     4   6   0         10   0                 1                     7 → 0
3     3   4   1         8    8                 0                     7 → 0 → 8
end: l1 and l2 are null, and carry is 0. The result is 807.
```

**Complexity:** O(max(m, n)) time. The result list is the only extra memory.

**Errors that I made:**
- The pointers started at `null`, not at `l1` and `l2`. The result was `NullPointerException`.
- `System.out.println` does not accept format arguments. Use `printf`.
- A method that returns `ListNode` had no `return` statement.
- I made the number as a string. The string is in reverse order (`"243"` for 342). Also, 100 digits are too many for all number types.
- **I used `/` and `%` in the wrong positions.** `% 10` gives the digit, and `/ 10` gives the carry. With the wrong order, the carry never became 0. The result was an infinite loop.
- I returned the **last** node, not the first node. Keep a different `head` variable.
- `|| carry != 0` in the loop condition adds a final carry: `[5] + [5] = [0, 1]`.

**Improvements:**
- Use `int carry`, not `Integer carry`. Then Java does not box the value in each loop.
- **Dummy node:** `ListNode dummy = new ListNode(0); tail = dummy;`. Then you do not need the check `current_node == null`. Return `dummy.next`.
- Start the sum at the carry: `int sum = carry;`. Then you add the carry only one time.
- On LeetCode, the difference between 1 ms and 2–3 ms is almost always random. The same code can give different times.

## 19. Remove Nth Node From End of List (Medium) — `0019-remove-nth-node-from-end-of-list.java` · `0019-remove-nth-node-from-end-of-list.py`

**Takeaway:** Start two pointers at a dummy node, with a gap of `n + 1` between them.

https://leetcode.com/problems/remove-nth-node-from-end-of-list/

**The meaning of `n`:** Count from the end. The last node is number 1. In `[1, 2, 3, 4, 5]` with `n = 2`, `5` is number 1 and `4` is number 2 from the end. The result is `[1, 2, 3, 5]`. From the front, the target is node number `length − n + 1`.

**Method (my version, one pass with a counter):** `curr` and `nextNode` start at a dummy node, and `nextNode` moves to the end. `gapToMove` counts the distance between the two pointers, and `curr` moves only when this gap becomes larger than `n + 1`. Thus, when `nextNode` is `null`, `curr` is immediately before the target: `curr.next = curr.next.next`.

**Visualization:** `[1, 2, 3, 4, 5]`, `n = 2`. Each row is one pass of the loop.

```text
pass  nextNode  gapToMove  curr
1     1         1          dummy
2     2         2          dummy
3     3         3          dummy
4     4         4 → 3      1        (gap > n + 1: curr moves)
5     5         4 → 3      2        (curr moves)
6     null      4 → 3      3        (curr moves; nextNode is null)

before:  dummy → 1 → 2 → 3 → 4 → 5 → null
after:   dummy → 1 → 2 → 3 → 5 → null      (curr = 3, curr.next = curr.next.next)
```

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

## 21. Merge Two Sorted Lists (Easy) — `0021-merge-two-sorted-lists.java` · `0021-merge-two-sorted-lists.py`

**Takeaway:** Connect the smaller node first. Then move the pointer of its list.

https://leetcode.com/problems/merge-two-sorted-lists/

**Method:** The two lists are sorted. Thus, the smaller of the two front nodes is always the next node of the result. Connect it after the tail of the result, then move the pointer of that list.

**Visualization:** `list1 = 1 → 2 → 4`, `list2 = 1 → 3 → 4`. `a` and `b` show the list of each node.

```text
step  list1 front  list2 front  take        result
1     1a           1b           1a (<=)     1a
2     2a           1b           1b          1a → 1b
3     2a           3b           2a          1a → 1b → 2a
4     4a           3b           3b          1a → 1b → 2a → 3b
5     4a           4b           4a (<=)     1a → 1b → 2a → 3b → 4a
6     null         4b           4b          1a → 1b → 2a → 3b → 4a → 4b
```

**Complexity:** O(n + m) time, O(1) space. The method uses the nodes that exist again. It does not make new nodes.

**Errors that I made:**
- **The order is important.** First, connect the node: `tail.next = node; tail = node;`. **Then** move the list pointer. If you move the pointer first, the method does not use the selected node. Also, a node can point to **itself**, and the result is an infinite loop.

**Improvements:**
- **Dummy node:** Start the result with an empty node: `ListNode dummy = new ListNode(0); tail = dummy;`. Then `tail` is never `null`, and you do not need the `headResult == null` branches. Return `dummy.next`.
- When one list is empty, the nodes that remain in the other list are already connected. Connect them with one line. Do not connect them one node at a time.
- After `if (a <= b)`, you can replace `else if (b <= a)` with `else`.
- With these two changes, the method has approximately 10 lines.

## 206. Reverse Linked List (Easy) — `0206-reverse-linked-list.java` · `0206-reverse-linked-list.py`

**Takeaway:** Bookmark `next`, turn `curr.next`, move `prev`, move `curr`. Return `prev`.

https://leetcode.com/problems/reverse-linked-list/

**Method:** Do the 4 steps above. Turn each `next` pointer in the opposite direction, one node at a time. Save the bookmark first, because the turn breaks the only link to the remaining list.

**Visualization:** `1 → 2 → 3`. The names are the names in my code (`current`, `nextHead`).

```text
         nextHead (bookmark)  turn          prev   current   reversed part     remaining list
start    -                    -             null   1         null              1 → 2 → 3
pass 1   2                    1.next = null 1      2         null ← 1          2 → 3
pass 2   3                    2.next = 1    2      3         null ← 1 ← 2      3
pass 3   null                 3.next = 2    3      null      null ← 1 ← 2 ← 3  (empty)

current is null: return prev (3 → 2 → 1).
```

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
