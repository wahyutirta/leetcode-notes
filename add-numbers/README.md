# Add numbers

## General solution

Add the numbers **one digit at a time, with a carry**. This is the same as column addition on paper:

- `sum = digit1 + digit2 + carry`
- The digit to keep: `sum % 10`
- The new carry: `sum / 10` (0 or 1)
- Continue while **one of the numbers** has digits, **or** while the carry is not 0.

Do not convert all of the input into an `int` or `long`. The numbers can be too long. They can have a maximum of 100 digits.

The same method works for Add Binary (`% 2`, `/ 2`), Add Strings, and Plus One.

---

## 2. Add Two Numbers (Medium) — `0002-add-two-numbers.java` · `0002-add-two-numbers.py`

https://leetcode.com/problems/add-two-numbers/

**Method:** The lists store the digits in **reverse** order: `342` is `2 → 4 → 3`. Thus, the head is the ones digit. Column addition also starts at the ones digit. Read the two lists from the head, and make the result during the walk.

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
