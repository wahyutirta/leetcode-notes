# Add numbers

## General solution

Add numbers **digit by digit with a carry**, the same way as column addition on paper:

- `sum = digit1 + digit2 + carry`
- digit to keep: `sum % 10`
- new carry: `sum / 10` (0 or 1)
- keep going while **either** number has digits left **or** the carry is not 0

Don't convert the whole input into an `int` or `long`: the numbers can be far too long (up to 100 digits).

The same idea works for Add Binary (`% 2`, `/ 2`), Add Strings, and Plus One.

---

## 2. Add Two Numbers (Medium) — `0002-add-two-numbers.java`

https://leetcode.com/problems/add-two-numbers/

**Idea:** the lists store the digits **backwards** (`342` is `2 → 4 → 3`), so the head is the ones digit. That's exactly where column addition starts, so walk both lists from the head and build the result as you go.

**Complexity:** O(max(m, n)) time, and the result list is the only extra memory.

**Traps I hit:**
- Pointers started at `null` instead of `l1` / `l2` → `NullPointerException`.
- `System.out.println` doesn't take format arguments → `printf`.
- Missing `return` in a method that returns `ListNode`.
- Building the number as a string: it reads backwards (`"243"` for 342), and 100 digits don't fit in any number type.
- **`/` and `%` swapped:** `% 10` is the digit, `/ 10` is the carry. With them swapped, the carry never reached 0 → infinite loop.
- Returned the **last** node instead of the first: keep a separate `head`.
- `|| carry != 0` in the loop condition handles a final carry: `[5] + [5] = [0, 1]`.

**Possible improvements:**
- `int carry` instead of `Integer carry` (no boxing on every loop).
- **Dummy node:** `ListNode dummy = new ListNode(0); tail = dummy;` removes the `current_node == null` check. Return `dummy.next`.
- Start the sum at the carry (`int sum = carry;`) so you add it only once.
- 1 ms vs 2–3 ms on LeetCode is mostly noise: the same code can give different times.
