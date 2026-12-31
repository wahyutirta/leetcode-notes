# Errors by cause

This page groups the errors from the "Errors that I made" lists of all families by their cause. It has 268 errors from 45 problems. The number in front of each error is the problem. For the full text, open the problem in its family.

Use this page to find the errors that come back. Before you submit, examine your code for the causes at the top of the table.

## Summary

| Cause | Errors | Problems | How to prevent it |
|---|---|---|---|
| [Wrong rule in the method](#wrong-rule-in-the-method) | 66 | 2, 3, 4, 6, 7, 9, 12, 13, 14, 15, 17, 18, 22, 28, 206, 238, 347, 402, 496, 503, 523, 560, 621, 703, 724, 739, 853, 973, 1046, 2672 | Before you write code, write the rule in one sentence. Trace it on paper with a small example and with an unusual example. |
| [Wrong value kept or returned](#wrong-value-kept-or-returned) | 29 | 1, 2, 4, 5, 8, 9, 14, 16, 26, 27, 28, 206, 238, 503, 560, 621, 739, 853, 973, 2672 | Before you write the loop, write what the method returns. At the end, examine that the `return` uses that variable. |
| [Java syntax and library](#java-syntax-and-library) | 41 | 2, 3, 6, 7, 8, 13, 17, 22, 28, 49, 155, 303, 347, 402, 503, 560, 621, 703, 767, 853, 973 | Keep the Java rules in the main README near you. Compile often, with small steps. |
| [Off by one: indices, limits and counts](#off-by-one-indices-limits-and-counts) | 28 | 1, 5, 6, 9, 18, 19, 22, 26, 35, 49, 155, 206, 238, 303, 347, 523, 560, 621, 724, 2672 | Write what each index means ("the next empty position", "the node before the target"). Test the smallest input and the last index. |
| [Empty, null and edge inputs](#empty-null-and-edge-inputs) | 20 | 2, 3, 6, 7, 17, 19, 20, 35, 155, 347, 402, 560, 621, 973, 2672 | Test these inputs each time: empty, one item, two items, the first item removed, negative numbers. |
| [The int range and overflow](#the-int-range-and-overflow) | 12 | 7, 8, 9, 16, 18, 242, 402 | Find the largest possible value. Examine the range before the multiplication, or calculate in a `long`. Cast the first value. |
| [Wrong order of steps](#wrong-order-of-steps) | 11 | 4, 5, 21, 22, 26, 28, 206, 560 | Write the steps of one pass as a numbered list. Ask for each step: "Which value does the next step need?" |
| [Types and casts](#types-and-casts) | 15 | 1, 7, 8, 17, 155, 242, 347, 621, 703 | Know the type of each expression. `char + int` is an `int`. A cast applies only to the value immediately after it. |
| [Objects, not values](#objects-not-values) | 9 | 3, 6, 20, 22, 28, 49, 560 | Use `.equals()` for `String` and `Integer`. Use `Arrays.toString` and `Arrays.equals` for arrays. |
| [Arithmetic with / and %](#arithmetic-with--and-) | 9 | 2, 4, 7, 9, 12, 238, 853 | `% 10` gives the last digit. `/ 10` removes it. `int / int` removes the fraction. `%` on a negative number is negative. |
| [Loops that do not stop or do not start](#loops-that-do-not-stop-or-do-not-start) | 11 | 3, 6, 12, 14, 18, 496, 503, 621 | For each loop, find the line that moves it to the end. In a `while` loop, `continue` skips the update at the bottom. |
| [Too slow](#too-slow) | 17 | 3, 15, 49, 155, 303, 496, 503, 560, 621, 703, 739, 2672 | Calculate the number of steps for the largest input before you write the code. |

## Check before you submit

1. Trace the rule on paper with a small example and with an unusual example.
2. Examine the `return`: does it use the variable that the question asks for?
3. Test: empty, one item, two items, the first item, the last index, negative numbers, the largest values.
4. For each loop, find the line that moves it to the end.
5. For each calculation, find the largest possible value.
6. For `String`, `Integer` and arrays, do not use `==`.
7. Before you write `<` or `<=`, say in words which item is in front and which item is behind.
8. When one test fails, find the rule that it breaks. Do not add an `if` for that one test.

## Wrong rule in the method

The code did what I wrote, but the rule was not correct. This is the most frequent cause.

**How to prevent it:** Before you write code, write the rule in one sentence. Trace it on paper with a small example and with an unusual example.

- **2:** I made the number as a string. It was in reverse order, and 100 digits do not fit in a number type.
- **3:** For a duplicate, I removed the duplicate. Remove the left character.
- **4:** I moved the pointer of the larger value. Move the pointer of the smaller value.
- **6:** Up direction: `step − numRows` is not correct. Use `cycle − step`.
- **6:** `i % numRows` only counts up. Use `% cycle`.
- **6:** I used `s.length()` as the cycle. The cycle is one trip down and up again.
- **7:** My range check examined `x`, not the reversed number.
- **9:** `x % 11 == 0` works only for numbers with 2 digits.
- **9:** I calculated `power` again from the shorter `x`, and the zeros in the middle were lost. Calculate it one time.
- **9:** I stopped when `x < 10`. Stop when `power` is 0.
- **12:** I forgot the digits 6, 7 and 8.
- **13:** For `IV`, I returned `next - current`, and `V` counted two times. Each step returns only its own symbol.
- **14:** I asked the question in the wrong direction. Ask: "Does the current word start with the prefix?"
- **14:** I made the word shorter, not the prefix.
- **15:** The second copy of a value found the same triplets again. If a held value is equal to the value before it, go to the next value.
- **15:** After a match, `j` stopped on the same value again. Move `j` past all equal values.
- **17:** Two fixed loops worked only for exactly 2 digits.
- **18:** I stopped early, as in 3Sum (`nums[i] > 0`). Negative numbers can still make the sum equal to the target.
- **18:** After a match, only one pointer moved. Move the two pointers.
- **22:** A rule that used only the last character lost `"(())"`. The rule must use the full string: the sum.
- **22:** "The sum is 0 at each even length" removed `"(("`. The sum must be 0 only at the end.
- **22:** `sum > n` was not sufficient. The limit is the number of characters that remain.
- **28:** I compared only with the start of the haystack. Try all start positions.
- **28:** I read `ch` from `needle`, not from `haystack`.
- **206:** A dummy node in front was turned like a real node. `prev = null` already does its function.
- **238:** I wanted to divide the total product. The problem does not allow division, and a 0 breaks it. Use the product before i × the product after i.
- **347:** A max-heap with `if (size() > k) poll()`: `poll()` removed the most frequent number. The heap type and the size limit must agree.
- **347:** Bucket sort with an `int[]`: two numbers with the same count wrote to the same position. A bucket must be a list.
- **402:** A special branch for the last index removed only one leftover digit, and not equal digits. After the loop, pop the k that is left from the top.
- **402:** `if (d.size() == 1 && k == 1) return "0";` patched one test and broke others (`"12"`, `k = 1` gave `"0"`).
- **496:** I thought that the different order of `nums1` and `nums2` needs 2n steps. Only the order of `nums2` matters. 2n steps are for a circular array.
- **496:** My first version stored the biggest number so far, from the left. The problem asks for the first greater number to the right.
- **503:** I thought that 739 skips the day or stops the loop when no warmer day comes. The day stays in the stack, and its answer stays 0.
- **503:** The current item got the value from the stack. The item that waits on the stack gets the answer: `result[top] = nums[i % n]`.
- **503:** An `if` popped only one item. Use a `while` loop.
- **503:** I tried to find "not found" inside the loop with `valFromArr == 0` and `i == 2 * top`. An item is "not found" if it is still in the stack after the loop.
- **503:** My code also pushed in round 2. With −1 written after the loop, the second copies got −1 over correct answers. Push only in round 1.
- **523:** I wanted to write the new index when a remainder comes back. Keep the first index: it gives the longest subarray. `[1, 2, 2]` with k = 2 shows it.
- **560:** I sorted the array, then used two pointers from the two ends. Sorting changes the order, and two pointers find pairs, not subarrays.
- **560:** A sliding window does not work with negative numbers. A new number can make the sum smaller.
- **560:** A map of prefixes counted only the subarrays that start at index 0. Look for `key - k` at each index.
- **560:** `if (key > k) break;` with negative numbers: a later number can make the sum smaller again.
- **560:** `if (val == null)` was the wrong condition. Add only when the map found `key - k`.
- **621:** The comparator made a min-heap: the task with the fewest left came first. Take the most left first.
- **621:** My rounds version took all tasks in each round and counted the rounds, not the boxes. It had no idle boxes.
- **621:** Finished tasks went into the waiting queue. A finished task must not wait.
- **703:** I wanted to `peek()` many times to find the k-th largest. `peek()` shows only the top.
- **703:** I thought that all numbers must stay in the heap. A number with k bigger numbers can never be the answer again: remove it.
- **724:** I did not decide what each column means. The edges stored "the sum before" (0), but each step stored "the sum up to i, with `nums[i]`".
- **724:** I checked in the right-to-left loop. Then the first match is the rightmost pivot. LeetCode asks for the leftmost.
- **739:** I read "warmer" as a lower value. Warmer is a higher value, and the answer is the number of days to wait.
- **739:** My plan peeked only one time for each day. Day `i` can answer many days. Use a `while` loop.
- **739:** My plan pushed `i` only when it answered no day. Always push `i`: day `i` also waits.
- **853:** My first version visited the cars in the input order. Only the car in front can block a car: sort by position.
- **853:** I compared the times with `==`. A faster car behind (a smaller time) also catches up: `<=`.
- **853:** I added 1 when a car caught up. A car that joins a fleet does not make a new fleet.
- **853:** Version 2: my pop condition was the wrong way. The cars in the stack are behind: pop when the top car has the smaller time.
- **853:** I compared each car with the car next to it, not with the fleet. The fleet keeps the time of its front car.
- **853:** I sorted from the back, and my two branches were the wrong way: I counted a fleet when a car joined.
- **973:** The heap held each distance one time for each point, but the `else` branch polled only one copy. The second copy came up with an empty deque, and the code crashed. Poll one time for each point.
- **1046:** I thought that I must change the array, as in LeetCode's explanation. The heap is the set of stones that are left.
- **1046:** My first version added a stone of weight 0 when two stones were equal. LeetCode removes both. Add the difference only if it is more than 0.
- **2672:** I thought that a second paint on the same position resets the count. A paint changes only the pairs next to the position.
- **2672:** I counted only the pairs of the new color. The answer counts the pairs of all colors.
- **2672:** I did not take away the old pairs before the paint.
- **2672:** `numOfBrokenColor` compared the neighbor with the new color, not with the old color. It took away pairs that did not exist.

## Wrong value kept or returned

The loop was correct, but the code kept or returned the wrong variable.

**How to prevent it:** Before you write the loop, write what the method returns. At the end, examine that the `return` uses that variable.

- **1:** I returned the values, not the indices.
- **2:** I returned the last node, not the first node. Keep a different `head` variable.
- **4:** I read the two middle values at the end. Save them during the walk.
- **5:** I returned `s`, not `longest`.
- **5:** `longest = (odd or even)` replaced the best result in each loop. Also compare with `longest`.
- **8:** I compared `result` without the sign with the helper result with the sign.
- **9:** `result` started as `false`, and the code never set it to `true`.
- **14:** `tmpPrefix` was `""`. No line put a real value in it.
- **14:** `lPrefix` did not change after `i = 0`. Keep the new, shorter prefix.
- **16:** I returned the distance, not the sum.
- **16:** I stored the three numbers. Store one `int`: the sum.
- **26:** I compared with the empty position. Compare with the last value that you kept.
- **26:** I counted with a `HashSet`, but I did not write into `nums`.
- **27:** My counter increased only on swaps. `i` is the correct count.
- **28:** I returned `i` after each inner loop, also when there was no match.
- **206:** I returned `curr`, not `prev`. At the end, `curr` is always `null`.
- **238:** `beforePoint[0]` stayed 0 (the default). The start of a product is 1. The 0 made me write special cases.
- **503:** `result` started at 0. "Not found" is −1. Fill it before the loop.
- **503:** I wrote the value from the stack, not the greater current value.
- **560:** `count = count + key` added the sum, not the number of subarrays. Use `count + val`.
- **560:** In my review, `result = result + 1` added 1, not the count. A test with only positive numbers cannot find this: test `[1, -1, 1]` with k = 1.
- **621:** I stored `n` (how many boxes to wait), not the ready box (`num + n + 1`). The task came back too early.
- **739:** I wanted to count the pops to get the wait. Some days leave the stack earlier. Push the index: the wait is `i - index`.
- **739:** I mixed the day numbers in the stack with the waits in the result. A pop of day `d` on day `i` writes `answer[d] = i - d`.
- **853:** I compared with one fleet position and the smallest speed of all cars. A fleet arrives at the time of its front car.
- **973:** `Map<Double, int[]>`: two points with the same distance wrote over each other, and one point came back two times.
- **2672:** `pairs` started at 0 for each query and forgot the earlier pairs. Declare it before the loop.
- **2672:** `if (pairs < 0) pairs = 0;` hid an error. The count is never below 0.
- **2672:** `continue` skipped `resArray[i] = pairs`. The answer stayed 0.

## Java syntax and library

The code did not compile, or a library method did not do what I expected.

**How to prevent it:** Keep the Java rules in the main README near you. Compile often, with small steps.

- **2:** `System.out.println` does not accept format arguments. Use `printf`.
- **2:** A method that returns `ListNode` had no `return` statement.
- **3:** `String(...)` is not Java. Use `String.valueOf(...)`.
- **3:** I wrote `lenght()`, not `length()`.
- **6:** `String` has no `append` method. Arrays have no `join()` method.
- **6:** `[]String` is not correct. Write `String[]`.
- **7:** `final` is a keyword. You cannot use it as a variable name.
- **8:** I called the helper with one argument, but it has two parameters.
- **13:** `map.add(...)` cannot be in the class body, and `HashMap` has `put`, not `add`.
- **13:** Do not put a comma after the last argument of `Map.of(...)`.
- **17:** `new List<>()`: `List` is an interface. Use `new ArrayList<>()`.
- **17:** For-each does not work on a `String`. Use `toCharArray()`. (Again in 22.)
- **17:** `Map.of` takes a maximum of 10 pairs, and you cannot change it.
- **22:** A method cannot be inside another method, and it cannot use the local variables of another method.
- **28:** If you declare `j` in the inner `for`, you cannot examine it after the loop.
- **49:** `new ArrayList<>({x})` is not Java. Use `new ArrayList<>(List.of(x))`.
- **155:** `int minVal = ...` in the constructor made a new local variable. The field stayed 0. Remove the type.
- **303:** `storage(left)`: a field is not a method. Write `storage.get(left)`.
- **303:** `right.get(1)`: `right` is the `int` parameter, not the row. I meant `rightRow.get(1)`.
- **347:** The `;` was inside the parentheses of `new PriorityQueue<>(...)`, and the `;` after `)` was missing.
- **347:** `heap.size` without `()`. `size()` is a method.
- **347:** `heap.pool()` is not a method. The name is `poll()`.
- **347:** `peek()` does not remove the top. All positions of the result got the same number.
- **347:** `for (int i; ...)`: a local variable needs a start value.
- **402:** `d.add(c)` with `d.peek()` and `d.remove()`: in an `ArrayDeque`, `add` works on the right, and `peek` and `remove` work on the left. Nothing was removed. Use only `push`, `peek` and `pop`.
- **402:** With `push`, my answer came out in reverse. An `ArrayDeque` reads from the top to the bottom: use `descendingIterator()`.
- **503:** A `}` was missing after the `while` body. The `push` went into the `while` loop, and the file did not compile.
- **560:** `mapSum.get(keyRow)` used `keyRow` in its own declaration.
- **560:** `if (val)` does not compile. A condition must be a `boolean`.
- **560:** `mapSum.put(key, )` had no value.
- **560:** I read `val != null` as "not found". `val != null` means that the map found the key.
- **621:** I thought that a queue in an `ArrayDeque` uses `push` and `pop`. They make a stack. A queue uses `offer` and `poll`.
- **621:** A map with one entry for each waiting task: `keySet()` gave a set, not the task. An `int[]` pair is simpler.
- **621:** A for-each loop cannot remove items from the queue. Use `while` with `peek()` and `poll()`.
- **703:** I thought that I must write the heap myself. Java has `PriorityQueue`.
- **703:** I thought that the top of a `PriorityQueue` is the largest value. By default, it is a min-heap: the top is the smallest.
- **703:** I looked for `empty()`. `PriorityQueue` has `isEmpty()`. Only `Stack` has `empty()`.
- **767:** I named the constant `COUNTER_POS`, but the comparator used `COUNT_POS`: a compile error. Use one name.
- **853:** A `;` was missing after `new ArrayDeque<>()`.
- **973:** `(a,b) Integer.compare(a,b)` for `Double`: the `->` and a `)` were missing, and `Integer.compare` is for `int`. Use `Double.compare`.
- **973:** `PriorityQueue<Double>` with a comparator that reads `a[0]`: 10 compile errors. The type in `<>` decides the type of `a` and `b`.

## Off by one: indices, limits and counts

An index, a loop limit or a count was one step too large or too small.

**How to prevent it:** Write what each index means ("the next empty position", "the node before the target"). Test the smallest input and the last index.

- **1:** `j <= nums.length` reads after the end. The last index is `length - 1`.
- **5:** `substring(begin, end)` does not include `end`. Use `right + 1`.
- **6:** `i % cycle` gives positions up to `cycle − 1`, but the rows go only to `numRows − 1`.
- **6:** `listResult.add(row)` adds at the end, not at index `row`.
- **9:** `>` in the power loop stopped one step too early. Use `>=`.
- **18:** With `i < n - 4`, the loop did not start for `[0, 0, 0, 0]`. Use `i <= n - 4`.
- **19:** The gap was `n`, and `curr` removed the wrong node. The gap is `n + 1`.
- **19:** The counter started at 1 for a gap of 0. Start counters at the real value.
- **22:** Each round adds one character. Use `2n` rounds, not `n`.
- **26:** `i` is an index. The count is `i + 1`.
- **35:** An index in a slice starts at the start of the slice. Add `middle` only for the right slice.
- **35:** The code examines `nums[middle - 1]`. Thus, the index is `middle - 1`, not `middle`.
- **49:** `new char[(int) 'a']` made 97 slots, not 26.
- **155:** `topPosition` had two meanings: the index of the top item, and the number of items. Give each index one meaning.
- **155:** A push after a pop wrote over the top item. `set` used the index of the top item, not the next free slot.
- **155:** I thought that each index needs `- 1`, because indices start at 0. Only the top item is at `topPosition - 1`. The next free slot is `topPosition`.
- **206:** `while (next.next != null)` stopped two nodes too early. Do the loop while `curr != null`.
- **238:** In the right-to-left pass, I multiplied by `nums[i + 1]`, not `nums[i]`, and the last index did not update `rightMultiply`. It was one step behind.
- **303:** `rightRow` sum − `leftRow` sum left out `nums[left]`.
- **303:** With the extra 0 slot, the sum before `nums[i]` is in slot `i`, not `i + 1`.
- **303:** A row with one value has only position 0, but I read position 1 (`SUM_POS`).
- **303:** After the shift, `sumRange` used the old indices (`left - 1`, `right`). The sum up to `nums[right]` is in slot `right + 1`.
- **347:** `size() > k + 1` kept k + 1 numbers in the heap. Use `size() > k`.
- **523:** I started the map with `put(0, 0)`, a count of items, but in the loop I stored the index `i`. `[2, 4]` with k = 6 gave false. With indices, the start is `put(0, -1)`.
- **560:** The outer loop `i < nums.length - 1` did not start a subarray at the last index.
- **621:** `taskCounter['A' - task]` is a negative index for each letter after A. Use `task - 'A'`.
- **724:** Each step added `nums[i]`, not the neighbor (`nums[i - 1]` for the sum before, `nums[i + 1]` for the sum after).
- **2672:** I used `i` (the query number) as the position. The position is `query[0]`.

## Empty, null and edge inputs

The method worked for normal input, but not for an empty input, one item, the head, or a negative number.

**How to prevent it:** Test these inputs each time: empty, one item, two items, the first item removed, negative numbers.

- **2:** The pointers started at `null`, not at `l1` and `l2`.
- **3:** The end of the string also ends a window. Compare the last window with `longest`.
- **3:** If Java unboxes an `Integer` that is `null`, it throws `NullPointerException`.
- **6:** `ArrayList.get(i)` on an empty list throws an exception. Make all rows first.
- **6:** `String` rows that you do not fill are `null`, and `String.join` writes `"null"`.
- **7:** For a negative `x`, the loop did not run, and the result was `"-"`.
- **17:** For an empty input, return `[]`, not `[""]`.
- **19:** Removal of the head crashed or removed the wrong node. Use a dummy node.
- **20:** For a closing bracket and an empty stack, return `false` immediately.
- **20:** If opening brackets remain at the end, the string is not valid.
- **35:** The left slice of `[1, 3]` with target `0` is empty, and `nums[-1]` crashed. An empty slice means "insert at 0".
- **35:** With one number, `middle - 1` was `-1`. Only `0` and `1` are possible results.
- **155:** A pop of the last item called `storage.get(-1)` and crashed. When the stack becomes empty, set `minVal` back to `Integer.MAX_VALUE`.
- **347:** I removed the loop with the `add`. The heap was empty, and `poll()` gave `null`.
- **402:** I examined the stack for the `"0"` answer. When only zeros are left (`"100"`, `k = 1`), the stack is not empty, but the answer is. Examine the answer.
- **560:** `mapSum.get(k).size()` threw `NullPointerException` when no subarray had the sum `k`.
- **560:** The map did not start with `0 → 1`. A subarray that starts at index 0 was lost.
- **621:** The empty box: every task that was left was waiting, so `heap.poll()` gave `null` and the code crashed.
- **973:** LeetCode accepted the version that crashes on ties: its hidden tests do not have that pattern. Add a custom testcase with equal distances.
- **2672:** A query that paints the same color again: the code took away nothing and added the pairs again.

## The int range and overflow

A value was too large for its type, or a calculation crossed the limit before the check.

**How to prevent it:** Find the largest possible value. Examine the range before the multiplication, or calculate in a `long`. Cast the first value.

- **7:** `-2147483648 * -1` stays `-2147483648`. `carry` must be a `long`.
- **7:** An `int` is never larger than 2,147,483,647. My check on an `int` was always false.
- **7:** `Integer.parseInt` throws an exception for a number that does not fit. Read it as a `long` first.
- **8:** I clamped only after the loop, and the `long` overflowed in the loop. Examine after each digit.
- **8:** I compared the value without the sign. Compare the signed value.
- **8:** `-2147483648` is in the range, but `2147483648` is not. Apply the sign before the check.
- **8:** The `MIN_VALUE` check used `>`. Clamp only if the value is less than the minimum.
- **9:** `power * 10 <= x` can overflow. Use `power <= x / 10`.
- **16:** `closest = Integer.MAX_VALUE` caused an overflow. Start with a real sum.
- **18:** The sum of four numbers up to 10⁹ is too large for an `int`. Cast the first value: `(long) nums[i] + ...`.
- **242:** A `char` can count only to 65,535. An `int` count does not have this limit.
- **402:** `Integer.parseInt` on an answer of up to 10^5 digits: `NumberFormatException`. Keep it as characters.

## Wrong order of steps

Each step was correct, but the steps ran in the wrong order.

**How to prevent it:** Write the steps of one pass as a numbered list. Ask for each step: "Which value does the next step need?"

- **4:** Two `if` blocks both ran, and one loop did two steps. Exactly one pointer moves in each step.
- **5:** `s.charAt(right)` ran before the bounds check. Put the bounds checks first in `&&`.
- **21:** I moved the list pointer before I connected the node. Connect first, then move.
- **22:** `for (char c ...)` was outside `for (String item ...)`. All strings got the same character.
- **22:** `resultList = tempResults;` was inside the loop. Put it after the loop.
- **26:** I wrote at `i` before I moved `i`. This wrote over a value that I had to keep.
- **28:** `&&` runs before `||`. `(a && b) || i != -1` caused an infinite loop.
- **206:** The bookmark was at the bottom of the loop. Do the bookmark first.
- **206:** `curr` started at `dummy.next` before I set `dummy.next`.
- **206:** `curr` and `next` started on the same node. The first turn removed the only link to node 2.
- **560:** I stored `key` only in the `if`. Store `key` at each index, after the look-up.

## Types and casts

Java changed a type in a way that I did not expect, or a cast was missing or incomplete.

**How to prevent it:** Know the type of each expression. `char + int` is an `int`. A cast applies only to the value immediately after it.

- **1:** `var int[] x` does not compile. `var` replaces the type.
- **7:** `long` to `int` needs a cast: `(int) value`.
- **8:** `int (result * sign)` is not a cast. Write `(int) (result * sign)`.
- **8:** `(int) result * sign` casts only `result`. Put the full expression in parentheses.
- **8:** A `char` is a number code. `c - '0'` gives the value of a digit.
- **17:** Generic types need objects. Use `Map<Character, ...>`, not `Map<char, ...>`.
- **17:** A `char[]` is not a `List<Character>`. Java does not change one into the other.
- **155:** I asked what happens if the minimum is `null`. An `int` cannot be `null`. An `int` field starts at 0, and 0 is not a correct first minimum.
- **242:** `chars[i] = chars[i] + 1` on a `char[]` gives "possible lossy conversion". Use `chars[i]++`.
- **242:** A `char` count is a character code. Codes 0 to 31 are invisible when you print them.
- **242:** `Arrays.toString` on a `char[]` shows characters, not numbers. Use an `int[]`.
- **347:** `int count = map.get(i)`: an `int` cannot be `null`. For a new key, Java throws `NullPointerException`. Use `Integer`.
- **347:** `heap.toArray()` gives an `Object[]`, not an `int[]`. Copy the values with `poll()` in a loop.
- **621:** `PriorityQueue<Integer>` with a comparator that called `taskCounter.get(a)` on a map with `Character` keys. `get` with an `Integer` returns `null`.
- **703:** I asked if `add` can return `null`. An `int` cannot be `null`, and `k <= nums.length + 1` makes sure that `add` always has an answer.

## Objects, not values

`==` or a method worked on the object, not on its contents.

**How to prevent it:** Use `.equals()` for `String` and `Integer`. Use `Arrays.toString` and `Arrays.equals` for arrays.

- **3:** `HashMap<Object, Object>.get` returns an `Object`, not an `int`.
- **6:** `Arrays.fill(rows, new StringBuilder())` puts one shared builder in all rows.
- **20:** `==` and `!=` on `String` values compare objects. Use `.equals()` or `char`.
- **20:** A `Map<String, String>` never finds a `char` key. The key types must be the same.
- **22:** `item == ""` compares objects. Use `item.isEmpty()`.
- **28:** `subHaystack == needle` compares objects. Use `.equals()`.
- **49:** `chars.toString()` on an array gives the object id. Use `new String(chars)`.
- **49:** `add` returns a `boolean`, not the list. The list in the map is the same object as `val`.
- **560:** `mapSum.put(key, row.add(x))`: `add` returns a `boolean`, not the list.

## Arithmetic with / and %

`/` and `%` were in the wrong positions, or they gave a result that I did not expect.

**How to prevent it:** `% 10` gives the last digit. `/ 10` removes it. `int / int` removes the fraction. `%` on a negative number is negative.

- **2:** I used `/` and `%` in the wrong positions. The carry never became 0, and the loop did not stop.
- **4:** `(a + b) / 2` with `int` values removes the `.5`. Divide as `double`.
- **7:** `%` on a negative number gave negative digits: `"-3-2-1"`.
- **9:** Each step removes two digits. Use `power / 100`, not `/ 10`.
- **12:** I used `/` and `%` in the wrong positions. `1994 / 1000` gives the digit. `1994 % 1000` keeps the remaining part.
- **12:** `x % 1` is always 0.
- **238:** I used `%` to divide the total product. `%` is the remainder: `24 % 2` is 0, not 12. `% 0` crashes.
- **853:** My first helper divided by a position. The time is the distance divided by the speed.
- **853:** `(target - position[i]) / speed[i]` divided as `int` before Java stored the `double`. The times 2.5 and 2.0 both became 2. Cast first.

## Loops that do not stop or do not start

The loop condition or the loop update was not correct.

**How to prevent it:** For each loop, find the line that moves it to the end. In a `while` loop, `continue` skips the update at the bottom.

- **3:** `while (true)` without `break` makes the code after it "unreachable".
- **6:** An inner loop on `j` did nothing, and each character was added `numRows` times.
- **12:** `f(n--)` sends the old value of `n`. The recursion did not stop. Use `n - 1`.
- **14:** `while (true)` had no `break` for `i = 0`.
- **14:** `isMatch = false` and then `while (isMatch)`: the loop never ran.
- **18:** `continue` in a `while` loop skipped `j = j + 1`. Use a `for` loop.
- **496:** `for (int i = 0; i < nums.length; val++)` increased `val`, not `i`. `i` stayed 0, and LeetCode gave Time Limit Exceeded.
- **503:** `while (!stackPos.empty())` with an `if` inside: when the `if` was false, nothing popped, and the loop never stopped (three versions). Put the comparison in the `while` condition.
- **503:** `for (i = 0; i < stackPos.size(); i++)` with a `pop` inside stopped in the middle. `size()` gets smaller while `i` gets bigger. Use `while (!stackPos.empty())`.
- **621:** `while (!heap.isEmpty()) heap.peek();` never stopped: `peek()` does not remove the item.
- **621:** `while (true)` had no `break`, so `return num;` was unreachable: a compile error.

## Too slow

The result was correct, but the method did too much work.

**How to prevent it:** Calculate the number of steps for the largest input before you write the code.

- **3:** I started the window again from the start. Keep the set, and remove from the left.
- **3:** `s.contains(c)` examines all of the input, not only the window.
- **15:** 3 nested loops are O(n³). This is too slow for n = 3,000.
- **49:** I compared each word with each group key: 50 million comparisons. Make a key from each word, and let the map find it.
- **155:** I wanted to make a new array for each push and each pop: O(n) for each call. Keep one list and a `top` index: O(1).
- **155:** `printf` in `pop` in the submission. Remove the debug output before you submit.
- **303:** My first version walked the range in each call: about 10^8 steps for 10^4 calls on 10^4 numbers. Do the work one time, in the constructor.
- **496:** `printf` in the submission. Remove the debug output before you submit.
- **503:** I thought that each `i` needs an inner loop of 2n steps: O(n²). One loop of 2n steps in total is sufficient.
- **503:** `printf` in the loop: 1515 ms, not 74 ms. Remove the debug output before you submit.
- **560:** I stored each prefix as a copied list: O(n²) or more. The problem asks only for the number.
- **560:** A map of the sums of all subarrays: n² / 2 map operations. One `count` for the sum `k` is sufficient.
- **621:** One loop for each box, the empty boxes too: about 1 million boxes for 10^4 × A with n = 100. Jump over the empty boxes.
- **703:** A max-heap needs k - 1 polls on each `add` to see the k-th largest. Keep a min-heap with k numbers.
- **739:** A nested loop is O(n²): about 5 billion steps for 100,000 days with the same temperature.
- **2672:** I asked if I must walk to the ends of the array for each query: O(n · q). Only the two neighbors can change.
- **2672:** `printf` for each query in the submission. Remove the debug output before you submit.
