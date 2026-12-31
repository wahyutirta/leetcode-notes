# Review sheet

The Tips of all families, the takeaway of each problem, and the syntax checklist, on one page. Read this page before you practice or before an interview. Each section gives the main idea of a family, what to do for each type of question, and one sentence for each problem. For the full method and my notes, open the family.

## Sums (Two Sum, 3Sum, 3Sum Closest, 4Sum)

Problems: 1, 15, 16, 18. Family: [sums](sums/).

**Sort the array. Hold some numbers with loops. Then find the last two numbers with two pointers from the two ends.**

| The question | Do this |
|---|---|
| Find the indices of two numbers with the sum `target` (1) | Do not sort, because a sort moves the indices. Use a `HashMap`. For each number, examine if you already found `target - nums[i]`. |
| Find all sets of 3 numbers with the sum 0 (15) | Sort. Hold 1 number. Use two pointers on the numbers after it. |
| Find the sum of 3 numbers that is nearest to `target` (16) | Use the same loops as 15. Keep the sum with the smallest distance to `target`. |
| Find all sets of 4 numbers with the sum `target` (18) | Sort. Hold 2 numbers. Use two pointers. Calculate the sum as a `long`. |

- If a held number is equal to the number before it, go to the next number. Then the results have no duplicates.

**Takeaways:**
- **1. Two Sum:** The question asks for indices. Thus, do not sort. Look for `target - nums[i]` in a `HashMap`.
- **15. 3Sum:** Sort, hold 1 number, and find the pairs with two pointers. Skip equal values to prevent duplicates.
- **16. 3Sum Closest:** Use the loops of 3Sum. Keep the sum with the smallest distance to `target`.
- **18. 4Sum:** Hold 2 numbers, and find the pairs with two pointers. Calculate the sum as a `long`.

## Two pointers

Problems: 4, 11, 26, 27. Family: [two-pointers](two-pointers/).

**Give each pointer one function. Move each pointer in one direction only. Then each pointer passes each element one time, and the time is O(n).**

| The question | Do this |
|---|---|
| Find a pair, or the widest range (11, and 15, 16, 18 in sums) | Start the pointers at the two ends. Move the pointer that cannot be part of a better result. In 11, move the pointer of the shorter line. |
| Remove values in place (26, 27) | `j` reads all values. `i` is the position for the next value that you keep. "Write, then move" returns `i`. "Move, then write" returns `i + 1`. |
| Use two sorted inputs together (4) | Use one pointer for each input. Take the smaller value, and move only that pointer. |

**Takeaways:**
- **4. Median of Two Sorted Arrays:** Do the merge walk to the middle. Keep only the last two values: `prev` and `curr`.
- **11. Container With Most Water:** Start with the widest container. Then move the pointer of the shorter line.
- **26. Remove Duplicates from Sorted Array:** `i` is the last value that you keep. Write a value only if it is not equal to `nums[i]`.
- **27. Remove Element:** `i` is the next position to fill. Put each value that is not `val` into position `i`.

## Sliding window

Problems: 3, 28. Family: [sliding-window](sliding-window/).

**For a contiguous subarray or substring, `right` adds an element to the window, and `left` removes an element. The two pointers never move back.**

| The question | Do this |
|---|---|
| Find the longest valid window (3) | Add `s[right]`. While the window is not valid, remove `s[left]` and move `left`. |
| Find the shortest valid window | Add `nums[right]`. While the window is valid, record the result, remove `nums[left]` and move `left`. |
| Use a window of fixed size `k` (28) | Add the new element. Then remove the element at `right - k`. |

- For sums with negative numbers, a sliding window does not work. Use prefix sum + hashmap ([prefix-sum](prefix-sum/)).

**Takeaways:**
- **3. Longest Substring Without Repeating Characters:** Move `right` to add a character. While the window has a duplicate, move `left`.
- **28. Find the Index of the First Occurrence in a String:** Try each start position where the needle fits. Stop the comparison at the first difference.

## Binary search

Problems: 35. Family: [binary-search](binary-search/).

**On sorted data, look at the middle value. Then remove the half that cannot contain the result.**

- Move the indices `low` and `high`. Do not use slices.
- Calculate `mid = low + (high - low) / 2`. This calculation cannot overflow.
- If the array does not contain the target, `low` is the insert position (35).

**Takeaways:**
- **35. Search Insert Position:** Remove the half that cannot contain the target. If the target is not there, `low` is the insert position.

## Linked list

Problems: 2, 19, 21, 206. Family: [linked-list](linked-list/).

**Save the next node before you change a link. Put a dummy node in front of the head.**

| The question | Do this |
|---|---|
| Reverse the list (206) | Bookmark `next`. Turn `curr.next = prev`. Move `prev`. Move `curr`. Return `prev`. |
| Remove the n-th node from the end (19) | Start two pointers at a dummy node. Keep a gap of `n + 1` between them. |
| Merge or add two lists (21, 2) | Use one pointer for each list. Continue while one list has nodes. In 2, also continue while the carry is not 0. |
| Find the middle or a cycle | `slow` moves 1 step, and `fast` moves 2 steps. |

**Takeaways:**
- **2. Add Two Numbers:** Add one digit at a time, with a carry. Continue while one list has nodes or the carry is not 0.
- **19. Remove Nth Node From End of List:** Start two pointers at a dummy node, with a gap of `n + 1` between them.
- **21. Merge Two Sorted Lists:** Connect the smaller node first. Then move the pointer of its list.
- **206. Reverse Linked List:** Bookmark `next`, turn `curr.next`, move `prev`, move `curr`. Return `prev`.

## Stack

Problems: 20, 155, 402, 496, 503, 739, 853, 901. Family: [stack](stack/).

**Use a stack when an item waits for a later item that answers it, and the newest waiting item gets its answer first. To give the minimum in O(1), each item keeps the minimum at its level.**

| The question | Do this |
|---|---|
| Are the brackets valid? (20) | Push each opening bracket. Each closing bracket must match the top of the stack. If the stack is empty or the top is incorrect, return `false`. At the end, the stack must be empty. |
| Give the minimum of the stack in O(1) (155) | Push the value and the minimum at its level: `min(value, the minimum below)`. After a pop, the new top item has the correct minimum. |
| How many days until a warmer day? (739) | Push the index of each day. While today is warmer than the day on top, pop that day `d` and write `answer[d] = i - d`. Then push today. |
| The next greater number in a circular array (503) | Walk two rounds with `i % n`. Push only in round 1. The items that stay in the stack get −1. |
| The next greater number for the values of another array (496) | One pass over the big array with the stack. Store `value → next greater` in a map. Then read the map for each value. |
| The span: the days in a row, back from today, with a price <= today (901) | A stack of `[price, span]`. Pop while the top price <= today, and add its span. Push `[today, span]`. |
| How many car fleets arrive at the target? (853) | Sort the cars by position, from the front. Each car compares its time with the time of the last fleet. A larger time starts a new fleet. A stack is not necessary. |
| Remove k digits to make the smallest number (402) | A stack that goes up from the bottom to the top. While removals are left and the top digit is bigger than the new digit, pop it. After the loop, pop the removals that are left. Skip the zeros at the start, and return `"0"` for an empty answer. |

- A string with an odd length is never valid (20).
- With an array or a list and a `top` index, `top` is the number of items. The top item is at `top - 1`. The next free slot is `top` (155).
- If the answer is a distance, push the index, not the value (739).
- Fill the result with the "not found" value before the loop. Then the loop only writes the answers that it finds (503).
- Read the word "first". "The first greater number to the right" is a stack. "The biggest number to the right" is one pass from the right, with no stack (496).
- An item can keep a count of the items that it removed (its span). Then one pop jumps over many days (901). It is the same idea as the minimum at each level in 155.
- If the answer is a count, and the real order comes from a value (the position), sort first. The direction of the walk decides if you need a stack. From the front, one variable is sufficient. From the back, a stack pops the cars that catch up (853).
- To build the answer from the whole stack, know the read order. An `ArrayDeque` reads from the top to the bottom: use `descendingIterator()`. A `Stack` and a Python list read from the bottom to the top (402).

**Takeaways:**
- **20. Valid Parentheses:** Push each opening bracket. Each closing bracket must match the top of the stack.
- **155. Min Stack:** Each item keeps the minimum at its level. After a pop, the new top item has the correct minimum.
- **402. Remove K Digits:** Keep the digits in a stack that goes up. A smaller digit pops the bigger digits before it while removals are left. After the loop, remove the k that is left from the top. Build the answer as characters: skip the zeros at the start, and return `"0"` for an empty answer.
- **496. Next Greater Element I:** Run the 739 stack one time on `nums2`, and store `value → next greater` in a map. Then each value of `nums1` is one map lookup. Only the order of `nums2` matters.
- **503. Next Greater Element II:** Walk the array two times with `i % n`. Push only in round 1. Round 2 only answers. The items that stay in the stack have no greater number: −1.
- **739. Daily Temperatures:** The stack holds the days that still wait. When a warmer day comes, pop each colder day `d` and write `answer[d] = i - d`.
- **853. Car Fleet:** Sort the cars by position, from the front. Each car compares its time with the time of the last fleet, not with the car next to it. A larger time starts a new fleet. From the front, a stack is not necessary.
- **901. Online Stock Span:** A stack of `[price, span]`. Pop each top price that is less than or equal to today's price, and add its span. One pop jumps over all the days that the popped day already covered.

## Backtracking

Problems: 17, 22. Family: [backtracking](backtracking/).

**If you do not know the number of nested loops, make each partial result one step longer in each round. Remove a partial result immediately when it cannot become a correct result.**

| The question | Do this |
|---|---|
| Find all letter combinations (17) | In each round, add each letter of the next digit to each string. |
| Find all valid strings (22) | In each round, add `(` and `)` to each string. Keep a string only if its sum is not less than 0 and not larger than the number of characters that remain. |

- Backtracking is the recursive form of the same method: add a choice, go one level down, then remove the choice.

**Takeaways:**
- **17. Letter Combinations of a Phone Number:** Make the results one digit longer in each round.
- **22. Generate Parentheses:** Add `(` or `)` in each round. Keep a string only if its sum is between 0 and the number of characters that remain.

## Math and simulation

Problems: 6, 7, 8, 12, 13. Family: [math-and-simulation](math-and-simulation/).

**Do the steps of the problem exactly, with integer arithmetic. `% 10` gives the last digit, and `/ 10` removes it.**

| The question | Do this |
|---|---|
| Read or reverse the digits of a number (7, 12) | Use `% 10` and `/ 10`. Do not change the number into a `String`. |
| Keep the result in the `int` range (7, 8) | Examine the value before the multiplication, or calculate in a `long` and compare after each digit. |
| Follow a pattern that repeats (6) | Use `i % cycle` to find the position in the cycle. |
| Convert Roman numerals (12, 13) | Convert one digit at a time with the (one, five, ten) letters. If a symbol is smaller than the next symbol, subtract it. |

- To add with a carry, `sum % 10` is the digit, and `sum / 10` is the carry. Continue while the carry is not 0 (2, in linked-list).
- Test the special cases: `numRows = 1`, negative numbers, and the limits of `int`.

**Takeaways:**
- **6. Zigzag Conversion:** The rows repeat in cycles of `2 × numRows − 2`. Find the row of each character with `i % cycle`.
- **7. Reverse Integer:** Take the digits with `% 10` and `/ 10`. Then examine if the result is in the `int` range.
- **8. String to Integer (atoi):** Read the digits one at a time with `c - '0'`. Examine the range after each digit, with the sign.
- **12. Integer to Roman:** Convert one digit at a time, with the (one, five, ten) letters of its position.
- **13. Roman to Integer:** Add each symbol. If a symbol is smaller than the next symbol, subtract it.

## Arrays and strings

Problems: 14. Family: [arrays-and-strings](arrays-and-strings/).

**Scan the input one time. Keep only the result so far, and make it correct for each next item.**

- Common prefix (14): the first string is the first prefix. For each next string, remove the last character of the prefix until the string starts with the prefix.

**Takeaways:**
- **14. Longest Common Prefix:** The first string is the first prefix. Make the prefix shorter until each string starts with it.

## Palindrome

Problems: 5, 9. Family: [palindrome](palindrome/).

**Compare the two sides: from the two ends to the center, or from a center to the two ends.**

| The question | Do this |
|---|---|
| Is it a palindrome? (9) | Compare the first and the last item. Then remove the two items, and continue to the center. |
| Find the longest palindrome in a string (5) | Expand from each center: `(i, i)` for an odd length, and `(i, i + 1)` for an even length. |

**Takeaways:**
- **5. Longest Palindromic Substring:** Each palindrome has a center. Expand from `(i, i)` and from `(i, i + 1)`.
- **9. Palindrome Number:** Compare the first digit (`x / power`) and the last digit (`x % 10`). Calculate `power` one time.

## Anagram

Problems: 49, 242. Family: [anagram](anagram/).

**To solve an anagram problem, find the anagram key. Then use the key as the question needs.**

- Two strings are anagrams if they have the same characters, the same number of times, in any order. The key keeps this information and removes the order.
- Anagrams give the same key. Strings that are not anagrams give different keys.
- Key 1, the sorted letters: `"eat"` gives `"aet"`. Key 2, the letter counts: `"eat"` gives `"[1, 0, 0, 0, 1, …]"`. The code for the two keys is in the general solution.

| The question | Use the key like this |
|---|---|
| Are two strings anagrams? (242) | Compare the two keys: `getKeyAnagram(s).equals(getKeyAnagram(t))`. |
| Put the anagrams in groups (49) | Put each word in a `Map` under its key: `map.computeIfAbsent(getKeyAnagram(w), k -> new ArrayList<>()).add(w);` |
| Find the anagrams of a pattern in a text (438, 567) | Compare the key of each window with the key of the pattern (the counts in a sliding window of fixed size). |

**Takeaways:**
- **49. Group Anagrams:** Make a key from each word: the sorted letters. The map puts the words with the same key in one group.
- **242. Valid Anagram:** Two strings are anagrams if their anagram keys are equal.

## Top k

Problems: 347, 621, 703, 767, 973, 1046. Family: [top-k](top-k/).

**To find the top k items, keep only k candidates in a min-heap, or put the items in buckets by their count.**

- A min-heap with a maximum of k items keeps the k best items. If the heap has k + 1 items, `poll()` removes the worst item. That item cannot be in the top k.
- If the key is a count, the count is between 1 and n. Then use the count as an index. You do not have to sort or compare.
- `PriorityQueue` is a min-heap: `peek()` gives the smallest item. To get the k-th largest with `peek()`, keep only the k largest items (703).
- If each step needs the largest item again, use a max-heap of all items. The heap is the set of items that are left: you do not change the array (1046).
- If a heap holds keys and a map holds the items, poll one key for each item, or put each key in the heap only one time. Better: put the item itself in the heap, and compare by its key (973).
- A task in cooldown is not in the heap. It waits in a queue with its ready box: the box where it ran + n + 1. All tasks wait the same n, so the front of the queue is always ready first (621).
- If you must build the answer, keep the letter in the heap item, not only the count (767). In 621, the count was enough.

| The question | Do this |
|---|---|
| The k most frequent numbers (347) | Count each number. Then use buckets (O(n)), or a min-heap with a maximum of k numbers (O(n log k)). |
| The k largest items, or the k-th largest item (215) | A min-heap with a maximum of k items. The top of the heap is the k-th largest item. |
| The k-th largest item after each new number (703) | The same min-heap, as a field of the class. It lives between the calls. Return `peek()`. |
| The k closest points (973) | A heap ordered by `x*x + y*y`, then `poll()` k times. A max-heap with a maximum of k items is faster: O(n log k). |
| The two largest items in each turn, until one item is left (1046) | A max-heap: `new PriorityQueue<>(Collections.reverseOrder())`. Each turn: `poll()` two times, then add the result back. |
| The least time to run tasks with a cooldown n (621) | A max-heap of counts and a waiting queue of `[count left, ready box]`. When the heap is empty, jump to the ready box of the front. Faster: the formula. |
| Put letters in an order with no equal neighbors (767) | 621 with n = 1: a max-heap of `[letter, count left]`, and a waiting queue with the ready position i + 2. If the heap is empty and no letter is ready for the next position, return `""`. |

**Takeaways:**
- **347. Top K Frequent Elements:** A count is between 1 and n. Use the count as the index of a bucket, and read the buckets from the highest count.
- **621. Task Scheduler:** One loop is one box (one unit of time). A max-heap holds the counts. A task in cooldown waits in a queue with its ready box (the box where it ran + n + 1). When nothing can run, jump to the next ready box.
- **703. Kth Largest Element in a Stream:** Keep a min-heap with only the k largest numbers, as a field of the class. Its top is the k-th largest.
- **767. Reorganize String:** It is 621 with n = 1: a letter placed at position i is ready again at i + 2. Keep the letter in the heap item, because you build the string. If no letter is ready for the next position, the order is not possible.
- **973. K Closest Points to Origin:** Put the points themselves in a heap, ordered by `x*x + y*y` as an `int`, and poll k times. The limits make the `int` safe. If the heap holds only the distances, equal distances are the trap: each poll must match exactly one point.
- **1046. Last Stone Weight:** A max-heap holds the stones that are left. Each turn: `poll()` the two heaviest, and add the difference back if it is more than 0. The heap replaces the array of the example.

## Prefix sum

Problems: 238, 303, 523, 560, 724. Family: [prefix-sum](prefix-sum/).

**For the sum of a subarray, store each balance (prefix sum). At each index, look for `key - k`.**

- The balance is the sum from index 0 to this index. The sum of a subarray is the difference of two balances: the later balance − the earlier balance.
- You want the difference `k`. Thus, at each index, look for the earlier balance `key - k`. Each earlier balance with this value starts one subarray.
- This method works with negative numbers. A sliding window does not.
- Start with the balance before index 0, the value 0: `mapSum.put(0, 1)` in 560, and slot 0 in 303. Then a range that starts at index 0 needs no special case.
- The map value is how many times the balance appeared before this index. Add the value, not 1. A value is more than 1 only when the balance comes back: with a 0 or a negative number. Test with `[1, -1, 1]`, k = 1 (560).

**Which sum to store.** First write what the sum means, in one sentence. Then the start value and the step follow:

| The sum means | Start | Step |
|---|---|---|
| the sum up to i, with `nums[i]` (560) | `up[0] = nums[0]` | `up[i] = up[i - 1] + nums[i]` |
| the sum before i, without `nums[i]` (724) | `before[0] = 0` | `before[i] = before[i - 1] + nums[i - 1]` |
| the sum after i, without `nums[i]` (724) | `after[n - 1] = 0` | `after[i] = after[i + 1] + nums[i + 1]` |
| an extra 0 slot: `slot[i + 1]` is the sum up to i (303) | `slot[0] = 0` | `slot[i + 1] = slot[i] + nums[i]` |

- Look at what the sum at `i` means, not at the start value. If it does not include `nums[i]` (724, 238), the step uses the neighbor: `nums[i - 1]` for before, `nums[i + 1]` for after. If the step makes a sum that includes `nums[i]` (303, 560), it adds `nums[i]`.
- A fast check: write index 1 by hand. `before[1]` must be `nums[0]`, and `up[1]` must be `nums[0] + nums[1]`.
- For products, the same table works, but the start is 1, not 0: 1 is "nothing" for a product (238).

**The "nothing" value at the start.** Try a range or a subarray that starts at index 0.

- If the formula then needs index −1 (`prefix[left - 1]`), or a subarray from index 0 is lost, put the "nothing" value at the start: 0 for a sum, 1 for a product, and `{0: 1}` in a map of balances, or `{0: -1}` in a map of first indices (523).
- Does the array need an extra place? Ask: "What is the largest index that my formula reads?" If it reads the sum of all n numbers (303: `slot[right + 1]` with `right = n - 1`), the array needs n + 1 places. If it reads only "before i" for each index (724, 238), n places are sufficient: the "nothing" value goes at index 0.

**What the map value means.** Before you write the map, decide what it stores for each balance or remainder: how many times (an occurrence), or where (a position).

| The question asks | The map value | Start | When the key comes back |
|---|---|---|---|
| how many subarrays (560, 974) | how many times it appeared | `{0: 1}` | Add the value to the count. Then add 1 to the value. |
| a subarray with a length (523) | the first index where it appeared | `{0: -1}` | Check the length `i - first index`. Do not overwrite the first index. |

- Use one unit in the map. If the loop stores the index `i`, the start is −1. If it stores the count of items `i + 1`, the start is 0 (523).

| The question | Do this |
|---|---|
| The number of subarrays with the sum k (560) | A map: balance → how many times. At each index, add the value of `key - k` to the count. Then store `key`. |
| A subarray with 2 or more numbers and a sum that is a multiple of k (523) | Store `balance % k` → the first index. Start with `{0: -1}`. If a remainder comes back and `i - first index >= 2`, return true. |
| The sum of many ranges `[left, right]` (303) | An array of balances with n + 1 slots. Slot 0 is 0. The sum is `prefix[right + 1] - prefix[left]`. Each call is O(1). |
| The pivot: the sum on the left = the sum on the right (724) | The sum before i and the sum after i, without `nums[i]`. Check from the left. With the total: after = total − before − `nums[i]`. |
| The product of all numbers except `nums[i]`, without division (238) | The product before i × the product after i. Start the two products at 1. A 0 needs no special case. |
| Subarrays with a sum that is divisible by k (974) | Store the remainder `balance % k`. Two equal remainders give a sum that is divisible by k. |

**Takeaways:**
- **238. Product of Array Except Self:** The answer is the product before i × the product after i, without `nums[i]`. Start the two products at 1. No division, and a 0 needs no special case.
- **303. Range Sum Query - Immutable:** The array never changes. Make the balances one time, in the constructor, with an extra 0 slot at the start. Then each sum is `slot[right + 1] - slot[left]`.
- **523. Continuous Subarray Sum:** Store `balance % k`. If a remainder comes back, the numbers between add up to a multiple of k. The map stores the first index of each remainder (a position, not a count), because the subarray needs 2 or more numbers.
- **560. Subarray Sum Equals K:** Store each balance. At each index, look for `key - k`: each earlier balance with this value starts one subarray with the sum k.
- **724. Find Pivot Index:** First decide what each stored sum means: here, the sum before i and the sum after i, without `nums[i]`. Then each step adds the neighbor, not `nums[i]`. Check from the left.

## Running count

Problems: 2672. Family: [running-count](running-count/).

**Keep one count for the full array. A query changes one position, and only the two pairs next to it can change: take away the old pairs, paint, then add the new pairs.**

- Declare the count before the loop. It stays between the queries.
- Do not walk the full array for each query: that is O(n · q). Look only at the left and the right neighbor: O(1).
- If the new value is the same as the old value, no pair changes.

| The question | Do this |
|---|---|
| Paint one position, then count the neighbor pairs with the same color (2672) | Before the paint, take away the old pairs of the position. After the paint, add the new pairs. |
| Change one value, then give a total for the full array | Keep the total. Take away the part of the old value, change the value, then add the part of the new value. |

**Takeaways:**
- **2672. Number of Adjacent Elements With the Same Color:** Keep one count for the full array. Each query changes only the two pairs next to its position: take away the old pairs, paint, then add the new pairs.

## Syntax

Full tables: [SYNTAX.md](SYNTAX.md) (the Java syntax that I use most, my compile errors, and the same syntax in Python).

**The most important difference:** Java finds a compile error before the code runs. Python finds most errors only when it runs the line. A typo such as `lenght(x)` in a branch that your test does not run gives no error. Thus, in Python, make tests that run each branch.

**Python checklist:**

Before you run or submit the Python version, examine these items:

1. `:` at the end of each `if`, `for`, `while`, `def` and `class` line. The body is indented.
2. `self.` before each helper method and each field.
3. `True`, `False`, `None` with a capital letter. `and`, `or`, `not`, not `&&`, `||`, `!`.
4. `i += 1`, not `i++`.
5. `//` for integer division. Be careful with `//` and `%` on negative numbers.
6. No overflow: for 7 and 8, compare with `2**31 - 1` and `-2**31` yourself.
7. `d.get(k)` or `k in d` before `d[k]`.
8. `nums.sort()` returns `None`. `lst.append(x)` returns `None`.
9. A list of lists: `[[] for _ in range(n)]`, not `[[]] * n`.
10. A `dict` key cannot be a `list`. Use a `str` or a `tuple`.
11. Each method returns a value on each path. A missing `return` gives `None`, not an error.
12. Run tests that use each branch. Python finds a typo or a wrong argument count only when it runs the line.
13. `heapq` is a min-heap, and it has no comparator. Push a tuple `(count, num)`. For a max-heap, push `(-count, num)`.
14. `if val:` is false for `None` and also for `0`. To test for a missing key, use `if val is not None:`.
