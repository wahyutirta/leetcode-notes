# LeetCode Notes

My LeetCode practice in Java (with a Python version of every solution). The problems are in groups. Each group is a **problem family**. Most families group the problems by technique. Two families group the problems by topic: `palindrome/` and `anagram/`.

```
problem-family/
├── 0015-3sum.java        ← my solution, paste-ready for LeetCode
├── 0015-3sum.py          ← the same solution in Python 3, with tests
├── 0016-3sum-closest.java
├── 0016-3sum-closest.py
└── README.md             ← the general solution for the family + notes per problem
```

Each `.java` file is one LeetCode submission. Most files use the class `Solution`. A design problem uses the class of the problem (155: `MinStack`). You can paste each file directly into LeetCode. Compile the files one at a time.

Each `.py` file has the same solution in Python 3, with the same steps. You can paste its class into LeetCode. To run its tests, run the file: `python3 sums/0015-3sum.py`.

**File header:** Each `.java` and `.py` file starts with a comment: the problem in my own words, the examples, the limits, and the keywords that tell me what to loop. The problem text is in my own words. It is not copied from LeetCode. The link goes to the full problem.

**Test all files:** Run `./run_tests.sh`. The script runs the tests in all `.py` files. Then it compiles each `.java` file alone, because most files use the class name `Solution`. The script adds the `ListNode` class and the `java.util` imports, because LeetCode also adds them. If a test or a compilation fails, the script shows the error. At the end, it gives exit code 1.

**Language:** The text in this repository follows the rules of ASD-STE100 Simplified Technical English (STE). Each sentence is short and has one instruction or one fact. Each word refers to one thing only. Java names, LeetCode names and code are technical names. They are not changed.

**Review sheet:** [REVIEW.md](REVIEW.md) has the Tips of all families, the takeaway of each problem, and the syntax checklist on one page.

**Errors by cause:** [ERRORS.md](ERRORS.md) groups the errors that I made in all families by their cause.

**Syntax:** [SYNTAX.md](SYNTAX.md) has the Java syntax that I use most, the compile errors that I made, and the same syntax in Python with its errors.

**Templates:** [TEMPLATES.md](TEMPLATES.md) has one template for each group of problems with the same idea: the pattern, the signal words, the shared code or the core code of each problem, the traps and the improvements. At the end, it has the tricks to remember.

**Cards:** [CARDS.md](CARDS.md) has one small card for each problem: a picture, the key line, one trap and one test. A card takes 10 seconds to read.

**Side project:** [jsonparser](jsonparser/) is a small JSON parser in Java, with its own notes. It is not a LeetCode problem, so it is not in the tables below. `run_tests.sh` does not run its tests.

**Sections in each family README:**
- **Tips:** the main idea that solves the problems of the family.
- **General solution:** the method for all problems in the family.
- **Takeaway:** one sentence under each problem heading: the main idea to remember.
- **Method:** how my solution works, and why it works.
- **Visualization:** my solution on one small example, step by step.
- **Complexity:** time and space.
- **Errors that I made:** the errors that I found during my work, and how to prevent them.
- **Improvements** and **Next step:** what to do when I solve the problem again.

## Families

| Family | Technique | Problems |
|---|---|---|
| [sums](sums/) | sort, hold numbers, two pointers from the two ends | 1, 15, 16, 18 |
| [two-pointers](two-pointers/) | from the two ends, read and write pointers, expand from the center, merge walk | 4, 11, 26, 27 |
| [sliding-window](sliding-window/) | a window that moves forward on a subarray or a substring | 3, 28 |
| [binary-search](binary-search/) | make the search range half as large in each step | 35 |
| [linked-list](linked-list/) | order of pointer updates, dummy node, reverse, two pointers | 2, 19, 21, 206 |
| [stack](stack/) | last in, first out; each item can keep the minimum at its level; a monotonic stack for the next larger value; sort first when only the item in front matters | 20, 155, 402, 496, 503, 739, 853, 901 |
| [backtracking](backtracking/) | make each partial result one step longer, for all choices | 17, 22 |
| [math-and-simulation](math-and-simulation/) | digits with `/` and `%`, the `int` range, carry, cycles, symbol rules | 6, 7, 8, 12, 13 |
| [arrays-and-strings](arrays-and-strings/) | scan the input directly, and keep the answer so far | 14 |
| [palindrome](palindrome/) | topic: compare the two ends, or expand from the center | 5, 9 |
| [anagram](anagram/) | topic: get the anagram key, then compare or group by the key | 49, 242 |
| [top-k](top-k/) | topic: the k most frequent or largest items: a min-heap of size k, or buckets by count | 347, 621, 703, 767, 973, 1046 |
| [prefix-sum](prefix-sum/) | store each balance (prefix sum); look for `key - k` | 238, 303, 523, 560, 724 |
| [running-count](running-count/) | keep one count for the full array; a query changes only the pairs next to its position | 2672 |

## Problems

| # | Problem | Difficulty | Family | Method |
|---|---|---|---|---|
| 1 | Two Sum | Easy | [sums](sums/) | examine all pairs (next step: HashMap, O(n)) |
| 2 | Add Two Numbers | Medium | [linked-list](linked-list/) | add one digit at a time, with a carry |
| 3 | Longest Substring Without Repeating Characters | Medium | [sliding-window](sliding-window/) | move `right` forward; if a character repeats, move `left` forward |
| 4 | Median of Two Sorted Arrays | Hard | [two-pointers](two-pointers/) | merge walk, keep `prev` and `curr` |
| 5 | Longest Palindromic Substring | Medium | [palindrome](palindrome/) | expand from each center (odd and even length) |
| 6 | Zigzag Conversion | Medium | [math-and-simulation](math-and-simulation/) | row cycle of `2 × numRows − 2` |
| 7 | Reverse Integer | Medium | [math-and-simulation](math-and-simulation/) | reverse the digits, read them as a `long`; outside the `int` range → 0 |
| 8 | String to Integer (atoi) | Medium | [math-and-simulation](math-and-simulation/) | `c - '0'` and `result * 10 + digit`; clamp to the `int` range |
| 9 | Palindrome Number | Easy | [palindrome](palindrome/) | compare the first and the last digit with `/` and `%` |
| 11 | Container With Most Water | Medium | [two-pointers](two-pointers/) | two pointers from the two ends; move the shorter line (Claude's solution) |
| 12 | Integer to Roman | Medium | [math-and-simulation](math-and-simulation/) | one digit at a time, with (one, five, ten) letters |
| 13 | Roman to Integer | Easy | [math-and-simulation](math-and-simulation/) | if a symbol is smaller than the next symbol, subtract it |
| 14 | Longest Common Prefix | Easy | [arrays-and-strings](arrays-and-strings/) | make the prefix shorter until each string starts with it |
| 15 | 3Sum | Medium | [sums](sums/) | sort, hold 1 number, two pointers |
| 16 | 3Sum Closest | Medium | [sums](sums/) | sort, hold 1 number, two pointers |
| 17 | Letter Combinations of a Phone Number | Medium | [backtracking](backtracking/) | make the results one digit longer in each round |
| 18 | 4Sum | Medium | [sums](sums/) | sort, hold 2 numbers, two pointers, `long` |
| 19 | Remove Nth Node From End of List | Medium | [linked-list](linked-list/) | dummy node, two pointers with a gap of `n + 1` |
| 20 | Valid Parentheses | Easy | [stack](stack/) | stack |
| 21 | Merge Two Sorted Lists | Easy | [linked-list](linked-list/) | connect the node, then move the pointer |
| 22 | Generate Parentheses | Medium | [backtracking](backtracking/) | one round per character; keep a string only if it can still become valid |
| 26 | Remove Duplicates from Sorted Array | Easy | [two-pointers](two-pointers/) | read and write pointers |
| 27 | Remove Element | Easy | [two-pointers](two-pointers/) | read and write pointers |
| 28 | Find the Index of the First Occurrence in a String | Easy | [sliding-window](sliding-window/) | fixed-size window |
| 35 | Search Insert Position | Easy | [binary-search](binary-search/) | recursive calls on half slices (next step: `low` / `high`, O(log n)) |
| 49 | Group Anagrams | Medium | [anagram](anagram/) | a key from each word (the sorted letters) in a `Map<String, List<String>>` |
| 155 | Min Stack | Medium | [stack](stack/) | each item keeps the minimum at its level; `topPosition` is the number of items |
| 206 | Reverse Linked List | Easy | [linked-list](linked-list/) | bookmark, turn, move `prev`, move `curr` |
| 238 | Product of Array Except Self | Medium | [prefix-sum](prefix-sum/) | the product before i × the product after i; start the two at 1; no division |
| 242 | Valid Anagram | Easy | [anagram](anagram/) | equal keys: the letter counts as text (`Arrays.toString`) |
| 303 | Range Sum Query - Immutable | Easy | [prefix-sum](prefix-sum/) | balances with an extra 0 slot, made one time in the constructor; `slot[right + 1] - slot[left]` |
| 347 | Top K Frequent Elements | Medium | [top-k](top-k/) | count, then buckets by count (the count is the index); read from the highest bucket |
| 402 | Remove K Digits | Medium | [stack](stack/) | a stack that goes up; a smaller digit pops the bigger digits before it while removals are left; pop the rest from the top; skip the zeros at the start |
| 496 | Next Greater Element I | Easy | [stack](stack/) | the stack on `nums2`, a map `value → next greater`; `nums1` reads the map |
| 503 | Next Greater Element II | Medium | [stack](stack/) | monotonic stack, two rounds with `i % n`; push only in round 1; fill −1 first |
| 523 | Continuous Subarray Sum | Medium | [prefix-sum](prefix-sum/) | store `balance % k` → the first index; the same remainder again with a length of 2 or more → true |
| 560 | Subarray Sum Equals K | Medium | [prefix-sum](prefix-sum/) | store each balance; at each index, look for `key - k` |
| 621 | Task Scheduler | Medium | [top-k](top-k/) | a max-heap of counts and a waiting queue of ready boxes; jump over the empty boxes (or the formula) |
| 703 | Kth Largest Element in a Stream | Easy | [top-k](top-k/) | a min-heap with only the k largest numbers, as a field of the class; `peek()` is the answer |
| 724 | Find Pivot Index | Easy | [prefix-sum](prefix-sum/) | the sum before i and the sum after i, without `nums[i]`; check from the left |
| 739 | Daily Temperatures | Medium | [stack](stack/) | a stack of the days that wait; a warmer day pops them: `answer[d] = i - d` |
| 767 | Reorganize String | Medium | [top-k](top-k/) | 621 with n = 1: a max-heap of `[letter, count left]`, ready again at i + 2; `""` if no letter is ready |
| 853 | Car Fleet | Medium | [stack](stack/) | sort by position from the front; a new fleet when a car's time > the time of the last fleet (version 2: from the back, a stack pops the cars that catch up) |
| 901 | Online Stock Span | Medium | [stack](stack/) | a stack of `[price, span]`; pop while the top price <= today, and add its span |
| 973 | K Closest Points to Origin | Medium | [top-k](top-k/) | a heap of points ordered by `x*x + y*y` as an `int`; poll k times (version 1: a heap of distances and a map) |
| 1046 | Last Stone Weight | Easy | [top-k](top-k/) | a max-heap of all stones; each turn polls the two heaviest and adds the difference back |
| 2672 | Number of Adjacent Elements With the Same Color | Medium | [running-count](running-count/) | keep one count; take away the old pairs, paint, then add the new pairs |

## Pattern summary

**Two pointers from the two ends** (sorted array, pairs):
- Set `l = 0` and `r = n − 1`.
- If the sum is too small, do `l++`. If the sum is too large, do `r--`.
- The data must be sorted.
- Problems: 3Sum, 3Sum Closest, 4Sum, and Container With Most Water. In Container With Most Water, move the pointer of the shorter line.

**Read and write pointers** (in place, O(1) space):
- `j` reads all values.
- `i` is the position for the next value that you keep.
- If you write and then move, return `i`. If you move and then write, return `i + 1`.

**Sliding window** (contiguous subarray or substring: "longest", "shortest", "at most K"):
- Fixed size `k`: add the new element. Then remove `nums[r − k]`.
- Longest valid window: increase `r`. **While the window is not valid**, increase `l`.
- Shortest valid window: increase `r`. **While the window is valid**, record the result, then increase `l`.
- Sums with negative numbers: a sliding window does not work. Use prefix sum + hashmap. See [prefix-sum](prefix-sum/).

**Binary search** (sorted data, find a position or an insert position, O(log n)):
- Set `low = 0` and `high = n − 1`. Do the loop `while (low <= high)`.
- Calculate `mid = low + (high − low) / 2`.
- If the value is too small, set `low = mid + 1`. If the value is too large, set `high = mid − 1`.
- If the array does not contain the target, `low` is the insert position.
- Move the indices. Do not use slices. A slice copies the data (O(n)), and it needs offsets.

**Linked lists** (you get only `head`):
- Reverse: Bookmark `next`. Turn `curr.next = prev`. Move `prev`. Move `curr`. Return `prev`.
- To remove a node, stand on the node **before** it. A dummy node in front of `head` lets you remove the head. Return `dummy.next`.
- k-th node from the end: Move the front pointer forward first. Then move the two pointers until the front pointer is `null`.
- Middle or cycle: `slow` moves 1 step, and `fast` moves 2 steps.

**Stack** (last in, first out):
- Brackets: push each opening bracket. Each closing bracket must match the top of the stack.
- Min stack: each item keeps the minimum at its level. After a pop, the new top item has the correct minimum. O(1) for each call.
- Next warmer or larger value (monotonic stack): push the index of each waiting item. While the new item is larger than the top item, pop the top `d` and write `answer[d] = i - d`. Then push `i`. O(n).
- Circular array (503): walk two rounds with `i % n`. Push only in round 1. Fill the result with −1 before the loop.
- Next greater for the values of another array (496): run the stack on the big array, and store `value → next greater` in a map. Then read the map.
- Look back, the span (901): a stack of `[price, span]`. Pop while the top price <= today, and add its span.
- Groups that merge (853): sort by position. From the front, keep only the time of the last group. From the back, a stack pops the cars that catch up.
- Remove digits for the smallest number (402): a stack that goes up from the bottom to the top. A smaller digit pops the bigger digits before it while removals are left. Remove the k that is left from the top.
- With a `top` index: `top` is the number of items. The top item is at `top - 1`. The next free slot is `top`.

**Anagram key** (the same letters in any order):
- Get the anagram key. Anagrams give the same key, and other strings give different keys.
- Key 1: sort the letters. `char[] c = s.toCharArray(); Arrays.sort(c); key = new String(c);`
- Key 2: count the letters in an `int[26]`. Then `key = Arrays.toString(count);`
- Two strings: compare the keys with `.equals`. Many strings: `map.computeIfAbsent(key, k -> new ArrayList<>()).add(word);`

**Top k** (the k most frequent items, the k largest items):
- Min-heap with a maximum of k items: add each item. If the size is k + 1, do `poll()`. At the end, the heap has the top k. O(n log k).
- k-th largest in a stream (703): keep the min-heap with k items as a field, between the calls. Each `add` is O(log k).
- The largest item, again and again (1046): a max-heap of all items. Each turn polls the two largest and adds the result back.
- Cooldown (621): a max-heap of counts and a waiting queue of `[count left, ready box]`. The ready box is the box where the task ran + n + 1.
- No equal neighbors (767): 621 with n = 1. Keep the letter in the heap item, because you build the string. Return `""` if the next position has no ready letter.
- The k closest points (973): a heap ordered by `x*x + y*y`. If the heap holds only the keys, equal keys need one poll for each item.
- Java: `new PriorityQueue<>((a, b) -> Integer.compare(count.get(a), count.get(b)))` is a min-heap by count. Change the order of `a` and `b` for a max-heap.
- Buckets: if the key is a count from 1 to n, use the count as the index of a list. Read from the highest index. O(n).

**Prefix sum + map** (the number of subarrays with the sum k, also with negative numbers):
- Before the loop: `mapSum.put(0, 1)`.
- At each index: `key = key + nums[i]`. Look for `key - k`, and add its value to `count`. Then store `key`.
- Today's balance − earlier balance = `k`. Thus, look for the earlier balance `key - k`.
- Many range sums (303): make the balances one time, with an extra 0 slot. The sum of `[left, right]` is `slot[right + 1] - slot[left]`.
- The "nothing" value at the start (238, 303, 523, 560, 724): use it when a range or a subarray can start at index 0. It is 0 for a sum, 1 for a product, `{0: 1}` in a map of counts, and `{0: -1}` in a map of first indices (523). Only 303 needs one extra place (n + 1), because it also reads the sum of all n numbers.
- Same remainder (523): store `balance % k`. Two equal remainders mean that the numbers between add up to a multiple of k. The map stores a position (the first index) when the question needs a length, and an occurrence (how many times) when it asks how many.
- Pivot (724): the sum before i and the sum after i, without `nums[i]`. With the total: after = total − before − `nums[i]`.
- Except self (238): the product before i × the product after i. Start the two products at 1. No division.

**Running count** (queries that change one position, then a count for the full array):
- Declare the count before the loop. Do not walk the full array for each query.
- For each query: take away the old pairs next to the position, change the value, then add the new pairs. O(1) for each query.

| If the problem contains these words | Use |
|---|---|
| substring, subarray, longest, shortest, at most K | sliding window |
| sorted, pair, palindrome, two lines | two pointers from the two ends |
| in place, O(1) extra space | read and write pointers |
| subarray sum, the number of subarrays with the sum k, negative numbers | prefix sum + map: store each balance; look for `key - k` |
| subarray, multiple of k, at least two elements | prefix sum + map of remainders: store `balance % k` → the first index; start with `{0: -1}` |
| sorted, find a position or an insert position, O(log n) | binary search with `low` / `high` |
| linked list: k-th node from the end, middle, cycle | two pointers (a gap, or slow and fast) |
| linked list: the head can change, or you can remove it | dummy node |
| all combinations, generate all valid strings | rounds or backtracking; remove partial results that cannot become valid |
| reverse the digits, convert a string to a number, 32-bit range | `result * 10 + digit`; check the `int` range after each digit |
| common prefix of many strings | make the prefix shorter until each string starts with it |
| anagram, the same letters in any order, group the words | get the anagram key; compare the keys, or group the words by the key in a `Map` |
| top k, the k most frequent, the k largest, the k-th largest | a min-heap with a maximum of k items, or buckets by count |
| stream, add a number, the k-th largest after each add | a min-heap with k items as a field of the class |
| the two heaviest in each turn, smash, until one is left | a max-heap; poll two, add the difference back |
| cooldown, the same task must wait n units, idle, the least time | a max-heap of counts and a waiting queue of ready boxes; or the formula |
| rearrange, no two neighbors are the same, or return "" | 621 with a cooldown of 1: a max-heap of `[letter, count]`, ready again at i + 2 |
| the k closest points, the distance to the origin, any order | a heap ordered by `x*x + y*y`; poll k times |
| immutable, the sum of a range, many calls | prefix sums with an extra 0 slot, made in the constructor |
| pivot, the sum on the left equals the sum on the right, leftmost | the total, then one pass from the left with the sum before i |
| except self, without division, the product of all other numbers | the product before i × the product after i |
| queries that change one position, then a count for the full array | running count: change only the pairs next to the position |
| the minimum in O(1) after each push and pop | min stack: each item keeps the minimum at its level |
| the next warmer day, the next larger value, how many days until | monotonic stack: push the index; a larger value pops the waiting items |
| circular array, the next greater number, search circularly | monotonic stack: two rounds with `i % n`; push only in round 1 |
| the next greater number of each value of a subset (nums1 in nums2) | the stack on nums2, then a map `value → next greater` |
| span, the days in a row back from today, less than or equal to today | a stack of `[price, span]`; pop and add the span |
| cars cannot pass, fleets, how many groups arrive at the target | sort by position from the front; a new group when the time is more than the time of the last group |
| remove k digits, the smallest number, the other digits keep their order | a stack that goes up; a smaller digit pops a bigger digit before it |

## What to loop

When I don't know what to loop, I ask: **"What do I do again and again, and how many times?"** The words in the problem usually tell me the count. Each solution file also has its own keywords in the header at the top.

**n times: I look at each item one time.**
- "each day", "next warmer", "next greater" → each item, from left to right. (739)
- "next greater" for the values of another array → each number of `nums2` one time with the stack, then each number of `nums1` one time with the map. (496)
- "subarray", "sum equals k" → each item, and I keep a running sum. (560)
- "subarray", "multiple of k", "at least two elements" → each item, with a running sum. I store each remainder one time, with its first index. (523)
- "pivot", "sum to the left", "sum to the right" → each index one time from the left, with the sum before it. (724)
- "except self", "without division" → two passes: left to right for the product before, right to left for the product after. (238)
- "two numbers", "sum is target" → each number, and I ask the map for `target - nums[i]`. (1)
- "longest substring", "without repeating" → `right` walks to the end. `left` moves forward only when the window has a repeated character. (3)
- "in place", "remove" → one pointer reads each value, and one pointer writes the values that I keep. (26, 27)
- a string to read: Roman symbols, atoi, brackets, anagram → each character. (8, 13, 20, 242)
- "zigzag", "numRows" → each character, and I find its row with `i % cycle`. (6)
- "longest palindromic substring" → each center, and I go out while the two ends are the same. (5)
- "group" → each word. (49)
- "common prefix" → each string after the first one. (14)
- "top k frequent" → I count each number. Then I read the buckets from the biggest count until I have k numbers. (347)
- "car fleet", "cannot pass" → I sort the cars. Then I look at each car one time from the front. I compare with the last fleet only. (853)
- "remove k digits", "smallest" → I look at each digit one time. A digit pops the bigger digits before it, a maximum of k pops in total. (402)

**2n times: I walk around two times, or one answer has 2n pieces.**
- "circular", "the next element of the last element is the first element" → I walk around the array two times, with `i % n`. In round 2, each item sees the items before it. (503)
- "n pairs" → one answer has 2n pieces: n `(` and n `)`. I add one piece in each round, so I need 2n rounds. For n = 2: `""` → `"("` → `"()"` → `"()("` → `"()()"`: 4 pieces, 4 rounds. (22)
- Other words that mean 2n: "shift" or "rotate" a string (look in `s + s`, as in 796 Rotate String), "concatenate the array with itself" (1929 Concatenation of Array), and "circular" with a window (2134 Minimum Swaps to Group All 1's Together II).

**One time for each query, each digit, or each piece of the answer.**
- "queries", "after each query" → one time for each query. I do not loop over the array. (2672)
- "letter combinations", "digits" → one round for each digit. Each round adds one letter to each answer. (17)

**Other counts that I can calculate.**
- "first occurrence" → each start where the needle fits: n − m + 1 times. (28)
- "median of two sorted arrays" → the merge walk to the middle: (m + n) / 2 + 1 steps. (4)

**Until a stop: I don't know the count, so I use `while`.** I write the stop in words first.
- "sorted" and "sum of 3 or 4 numbers" → I hold 1 or 2 numbers. Then two pointers walk toward each other until they meet. (15, 16, 18)
- "two lines", "most water" → two pointers start at the two ends and walk until they meet. (11)
- "sorted" and "insert position" → I cut the search range in half until it is empty. (35)
- "linked list" → node by node until I get to `null`. (2, 19, 21, 206)
- "the two heaviest" in each turn, "until one stone is left" → while the heap has 2 or more items. Each turn removes at least one item. (1046)
- "tasks", "cooldown n" → one box at a time, while tasks are left. When nothing is ready, jump to the next ready box. (621)
- "rearrange", "no two neighbors are the same" → one position at a time, from 0 to `s.length() - 1`. Stop early if no letter is ready. (767)
- "k closest" → each point one time into the heap, then `poll()` k times. (973)
- "reverse the digits", "palindrome number" → I take the digits off with `% 10` and `/ 10` until none are left. (7, 9)
- "next greater", "next warmer" → inside the `for`, a `while` pops until the top is not smaller. (739, 503)

**No loop.**
- "integer to Roman" → I do the thousands, the hundreds, the tens, then the ones. (12)
- "design a class" → each method does one small step. (155)
- "stream", "add" a number → no loop in `add`: a min-heap keeps the k largest numbers. The constructor looks at each number one time. (703)
- "Immutable", "sum of a range" → one loop over `nums` in the constructor, and no loop in `sumRange`. (303)
- "span", "next(price)" → no loop over the old days: a `while` pops the smaller prices, and each pop jumps over many days. (901)

## Reading the limits

The limits (LeetCode calls them "Constraints") are not noise. Before I code, I read each line and ask: **"What does this line allow, and what does it make impossible?"**

**The size tells me how fast my code must be.** A common rule: about 10^8 simple steps run in about one second.
- n <= 20 → I can try all choices (2^n).
- A very small n (1046: 30 stones) → a sort in each turn also works. I use a heap because it is clean, not because it is necessary.
- n <= 500 → O(n³) is OK.
- n <= 10^4 → O(n²) is about 10^8 steps. It is often OK, but slow.
- n <= 10^5 or more → I need O(n log n) or O(n). In 739, there are 10^5 days, so a nested loop is too slow.
- Many calls on the same data (10^4 calls, 10^4 numbers) → a loop in each call is about 10^8 steps. I do the work one time, before the calls. (303)
- "LeetCode asks for O(log n)" → binary search. (35)

**The values tell me the type and the traps.**
- Values up to 10^9, and I add 2 or more of them → the sum can be too large for an `int`. I use `long`. (18)
- "each answer fits in a 32-bit int" → `int` is safe for the products. I do not need `long`. (238)
- Negative values are allowed → a sliding window on sums does not work. (560)
- `0 <= nums[i]` and "the total fits in a 32-bit int" → `key % k` is never negative, and `key` needs no `long`. (523)
- 0 is allowed → 0 is a normal value. It is not a sign for "not found". (503)
- 0 is not allowed (`1 <= color`) → I can use 0 to mean "nothing". (2672)
- The full `int` range (`-2^31 <= x <= 2^31 - 1`) → I check the overflow when I reverse or read digits. (7, 8)
- Coordinates up to 10^4 → `x*x + y*y` is a maximum of 2 × 10^8, so it fits in an `int`. I do not need `double` or a square root. (973)
- `0 <= position < target` and `speed > 0` → each time is more than 0. Thus, a start value of 0 makes the first car a new fleet. (853)
- `num.length <= 10^5` → the answer can have 10^5 digits. I never parse it into an `int` or a `long`. I keep it as characters. (402)

**The words tell me which cases cannot happen, so I do not write code for them.**
- `0 <= length` → the input can be empty, and I need a test for it. (3, 703)
- `1 <= length` → the input is never empty. (17)
- "exactly one answer exists" → there is no "not found" case. (1)
- "called only when the stack is not empty" → `pop`, `top` and `getMin` need no check for an empty stack. (155)
- `k <= nums.length + 1` → at the start, I can have one number fewer than k. After the first `add`, I always have k numbers, so `add` always has an answer. (703)
- "sorted", "all values are different" → binary search works, and I do not handle duplicates. (35)
- "all numbers are different" → a value can be a map key, and the stack can hold values, not indices. (496)
- "all values of position are different" → no two cars start at the same place. The sort has no ties. (853)
- "num has no zeros at the start" → the input has none, but the answer can have them after a removal (`"10200"` → `"0200"`). (402)
- "lowercase letters" or "uppercase letters" → an `int[26]` can count them, with `c - 'a'` or `c - 'A'` as the index. (242, 621, 767)
- "a maximum of 3 * 10^4 calls" → an array of that size is sufficient. (155)

## Java rules to remember

- `==` on `String`, `Character` or `Integer` compares **objects**. Use `.equals()`, or make one side a primitive.
- In `(long) a + b + c + d`, cast the **first** value. `long x = a + b + c + d;` causes an overflow before Java stores the value.
- `Math.abs(Integer.MIN_VALUE)` is a negative value. `target - Integer.MAX_VALUE` can cause an overflow. Set the first "best" value to a real result.
- In a `while` loop, `continue` does not do the `i++` at the bottom. The result is an infinite loop. Use a `for` loop.
- `f(n--)` sends the **old** value of `n`.
- `&&` runs before `||`.
- `ArrayList.get(i)` with an index that does not exist **throws** an exception. `Map.get` returns `null`.
- `List` and `Map` are interfaces. Use `new ArrayList<>()` and `new HashMap<>()`.
- Generics need objects. Use `Character`, not `char`.
- For-each does not work on a `String`. Use `toCharArray()` or `charAt(i)`.
- `"a"` is a `String`, and `'a'` is a `char`.
- `{1, 2, 3}` works only when you declare an array variable. In a method call, use `new int[]{...}` or `List.of(...)`.
- `nums = other;` in a method does not change the array of the caller. Write into `nums[i]`.
- `Map.of` holds a maximum of 10 pairs. You cannot change it.
- `x / 1000` gives the first digit. `x % 1000` keeps the digits that remain.
- For a carry, `sum % 10` is the digit and `sum / 10` is the carry.
- `substring(begin, end)` does **not** include `end`. To include index `right`, use `right + 1`.
- Put the bounds checks **first** in `&&`: `right < s.length() && s.charAt(right) == ...`.
- `x % 0` throws `ArithmeticException`.
- `%` is the remainder, not the division: `24 % 2` is 0. Division is `/`.
- `var` replaces the type. Write `var x = ...` or `int[] x = ...`. Do not write `var int[] x`.
- `String(...)` is not a method. Use `String.valueOf(...)`.
- `String` has no `append` method. Arrays have no `join()` method. Use `String.join`.
- `System.out.println` does not format text. Use `printf`. Remove the debug output before you submit.
- If a `while (true)` loop has no `break`, the code after the loop is an "unreachable statement".
- If Java unboxes an `Integer` that is `null` (for example, from `map.get`), it throws `NullPointerException`.
- `Arrays.fill(arr, new StringBuilder())` puts **one** builder in all slots. All slots share this builder.
- `Arrays.copyOfRange` makes a copy. Thus, recursive calls on slices are O(n), not O(log n). The indices in a slice start at 0 again. To get the real position, add the start index of the slice.
- On very large arrays, `(low + high) / 2` can cause an overflow. Use `low + (high - low) / 2`.
- Linked lists: Save `curr.next` before you write over it. If you do not save it, you lose the remaining list.
- A pointer cannot stand before `head`. If the head can be removed, use a dummy node.
- Start counters at their real value. If a gap counter starts at `1` for a gap of `0`, all comparisons are incorrect by one.
- A method cannot be inside another method. Put each method directly in the class.
- A method cannot use the local variables of another method. Use a field or a parameter.
- `final` is a keyword. You cannot use it as a variable name.
- A cast applies only to the next value: `(int) a * b` casts only `a`. Write `(int) (a * b)`.
- `Integer.parseInt` throws `NumberFormatException` if the number does not fit in an `int`.
- An `int` variable can never be larger than `Integer.MAX_VALUE`. To find an overflow, calculate in a `long`, or examine the value before the multiplication.
- The `int` range is not symmetric: `-Integer.MIN_VALUE` is still `Integer.MIN_VALUE`.
- `c - 'a'` is already an `int`. You do not need `(int)` casts.
- `map.getOrDefault(key, 0) + 1` counts without an `if` for `null`.
- `Map.equals` compares all keys and values of two maps, in the two directions.
- With `==`, two `Integer` values larger than 127 are different objects, also if the numbers are equal. Use `.equals`, or unbox to `int`.
- `char + int` is an `int`. On a `char[]`, `a[i] = a[i] + 1` gives "possible lossy conversion". `++` and `+=` include the cast.
- A `char` holds 0 to 65,535. A larger count in a `char` starts again at 0.
- A `char` count is stored as a character code. Codes 0 to 31 are invisible when you print them.
- `Arrays.toString(array)` gives the contents as text. `array.toString()` gives the object id (for example `[I@1b6d3586`).
- `Arrays.toString` on a `char[]` shows characters, not numbers. To see numbers, use an `int[]`.
- An array as a map key compares as an object. Two arrays with the same numbers are two different keys. Use a `String` key.
- `new ArrayList<>(List.of(x))` makes a list with one item that you can change. A list from `List.of(x)` alone cannot change.
- `list.add(x)` returns a `boolean`, not the list.
- To sort the letters of a word: `char[] c = s.toCharArray(); Arrays.sort(c); String sorted = new String(c);`.
- `PriorityQueue` is a min-heap. For another order, give a comparator: `(a, b) -> Integer.compare(x(a), x(b))`. Change the order of `a` and `b` for a max-heap.
- `Integer.compare(x, y)` returns a negative number, 0 or a positive number, not a `boolean`. Use only its sign. In a comparator, a negative result puts `a` first.
- `poll()` removes the top of a heap and returns it. `peek()` only returns it. On an empty heap, the two methods return `null`.
- A heap is not sorted. A for-each loop over a heap does not give the items in order.
- Do not change the priority of an item after you add it to a heap. The heap does not see the change.
- `new List<Integer>[n]` is not permitted. Use a `List<List<Integer>>`, or `new List[n]` (with a warning).
- A local variable has no start value. `for (int i; ...)` does not compile. Write `for (int i = 0; ...)`.
- A condition must be a `boolean`. `if (val)` does not compile for an `Integer`. Write `if (val != null)`.
- `val != null` means that `val` has a value (the map found the key). `val == null` means "not found".
- A variable cannot be in its own declaration: `List<Integer> x = map.get(x);` does not compile.
- `continue` skips all the lines after it in the loop. If each item needs a result, write the result before `continue`.
- In a constructor, `int minVal = 0;` makes a new local variable, and the field does not change. To set the field, write `minVal = 0;` without the type.
- An `int` field starts at 0 if you do not set it. An `int` can never be `null`.
- `list.set(i, x)` changes an item that exists. `list.add(x)` adds an item at the end. `set` with `i == list.size()` throws an exception.
- If `top` is the number of items, the top item is at `top - 1`, and the next free slot is `top`.
- `new Integer(x)` is deprecated. Write `list.add(x)`. Java changes the `int` into an `Integer` automatically.
- `Stack` is an old class, and it is slow. Use `ArrayDeque` (`push`, `pop`, `peek`, `isEmpty`).
- On an empty `ArrayDeque`, `peek()` returns `null`, but `pop()` throws an exception. `ArrayDeque` does not allow `null` items.
- For a queue in an `ArrayDeque`, use `offer` (or `add`) and `poll`. `push` and `pop` make a stack.
- A for-each loop cannot remove items. To remove while you read, use `while` with `peek()` and `poll()`.
- `while (true)` without a `break` makes the code after it unreachable: a compile error.
- `pop()` returns the item that it removes. Write `int day = stack.pop();`. You do not need `peek()` before `pop()`.
- `poll()` on a `PriorityQueue` also returns the item that it removes. `new PriorityQueue<>(Collections.reverseOrder())` is a max-heap.
- For `Double` values, use `Double.compare(a, b)`, not `Integer.compare`. A lambda needs the arrow: `(a, b) -> Double.compare(a, b)`.
- `(target - pos) / speed` with two `int` values divides as `int` first. Then Java stores the result in a `double`, but the fraction is already gone. Cast first: `(double) (target - pos) / speed`.
- `Arrays.sort(cars, (a, b) -> Double.compare(b[0], a[0]))` sorts a `double[][]` by the first item of each row, from the largest to the smallest.
- `ArrayDeque`: `push`, `peek` and `pop` work on the left (the head, the top). `add` puts an item on the right (the tail, the bottom). Thus, `add` + `peek` makes a queue, not a stack. For a stack, use only `push`, `peek` and `pop`.
- `Stack.push` adds on the right, but `ArrayDeque.push` adds on the left. Thus, `for (c : stack)` reads from the bottom to the top for a `Stack`, but from the top to the bottom for an `ArrayDeque`. To read an `ArrayDeque` from the bottom to the top, use `descendingIterator()`.
- `char` values compare as numbers: `'4' > '3'` is true. A cast to `int` is not necessary.
- The type in `PriorityQueue<...>` decides the type of `a` and `b` in the comparator. To read `a[0]`, the heap must be `PriorityQueue<int[]>`.
- A `for` loop examines its condition again before each pass. `i < stack.size()` reads the new size after each pop, and the loop stops in the middle. To pop all items, use `while (!stack.isEmpty())`.
- `while (!stack.isEmpty())` with an `if` inside: if the `if` is false, nothing changes, and the loop never stops. Put all the conditions in the `while`.
- `Arrays.fill(result, -1)` sets all items of an array to one value.
- `PriorityQueue` is a min-heap by default: `peek()` gives the smallest item. For numbers, `new PriorityQueue<>()` needs no comparator.
- `PriorityQueue` has `isEmpty()`, not `empty()`. Only the old `Stack` class has `empty()`.
- A field is not a method: `storage.get(i)`, not `storage(i)`.

## Java → Python notes

Each `.py` file does the same steps as its `.java` file. These are the differences:
- For `/` on `int` values, use `//` in Python. In Python, `/` always gives a float. 4 Median needs this float.
- Python `int` values never overflow. Thus, the Python files do not use `long` casts (4Sum). In Java, the overflow errors above are still important.
- With negative numbers, Python `//` and `%` round down to minus infinity (`-7 // 2 == -4`). Java rounds to zero (`-7 / 2 == -3`).
- `nums[a:b]` makes a copy, as `Arrays.copyOfRange(nums, a, b)` does. It also does not include `b`.
- `null` is `None`. Examine it with `is None`. `&&`, `||` and `!` are `and`, `or` and `not`.
- `HashMap` is `dict`, `HashSet` is `set`, and `ArrayList` is `list`. For `Stack`, use a `list` with `append` and `pop`. For `StringBuilder`, use a list of parts and `"".join(...)`.
- Python has no `char` type. `s[i]` is a string with 1 letter. `ord(c)` changes a character into its code. `chr(n)` changes a code into its character.
- Python has no method overloading. Thus, the helper `intToRoman` with 4 arguments (12) has the name `digit_to_roman` in Python.
- `for i in range(n)` replaces `for (int i = 0; i < n; i++)`. A `while` loop with `continue` has the same problem as in Java: the loop does not increase the counter.
- After the loop `for (j = 0; j < n; j++)`, the Java `j` is `n`. After `for j in range(n)`, the Python `j` is `n - 1`. If `n == 0`, Python does not set `j`. If the code examines `j == n` after the loop (28), use a `while` loop in Python.
- A Java array cannot be a map key, because Java compares arrays as objects. In Python, a `tuple` can be a `dict` key: `tuple(count)`. A `list` cannot.
- `PriorityQueue` is `heapq`: functions on a normal `list`. It is a min-heap, and it has no comparator. Push a tuple `(count, num)`. For a max-heap, push `(-count, num)`. Python 3.14 also has `heappush_max` and `heappop_max`.
- `if val:` in Python is false for `None` and also for `0`. To test for a missing key, use `if val is not None:`.
- A design problem (155) has a class with fields. A Java field is a `self.` field in Python. Set it in `__init__`. Without `self.`, Python makes a local variable, as `int minVal = ...` does in a Java constructor.
- `Arrays.fill(result, -1)` is `result = [-1] * n` in Python.
- `heapq.heapreplace(heap, x)` removes the smallest item, then pushes `x`. It does the same as `poll()` and then `add(x)`.
- `list(itertools.accumulate(nums, initial=0))` makes the prefix sums with the extra 0 slot.

## Problems to do again

- [ ] 1 Two Sum: write the O(n) `HashMap` version.
- [ ] 2 Add Two Numbers: use a dummy node and an `int carry`.
- [ ] 3 Longest Substring: use a `boolean[128]`. Then write the version that moves `left` directly.
- [ ] 5 Longest Palindromic Substring: record only the indices. Call `substring` one time at the end.
- [ ] 11 Container With Most Water: write the solution myself. The repo has Claude's version. I only read the two-pointer proof.
- [ ] 14 Longest Common Prefix: write it without the `isMatch` flag, and start at `i = 1`. Then write the vertical version.
- [ ] 4 Median: write the O(log(m + n)) binary search on the cut.
- [ ] 6 Zigzag: write the O(n) version that jumps directly to each index.
- [ ] 17 Letter Combinations: write the backtracking version with one `StringBuilder`.
- [ ] 21 Merge Two Lists: write the dummy node version.
- [ ] 18 4Sum: add the early exits (the smallest and the largest possible sum).
- [ ] 19 Remove Nth Node: write the version with two loops and no counter.
- [ ] 35 Search Insert Position: write the `low` / `high` O(log n) version.
- [ ] 206 Reverse Linked List: write the recursive version.
- [ ] 22 Generate Parentheses: write the backtracking version with the counts as parameters.
- [ ] 7 Reverse Integer: make the number with `result * 10 + digit`, without a string and without `long`.
- [ ] 8 String to Integer: check before the multiplication, without `long` and without `strip()`.
- [ ] 242 Valid Anagram: write the one-array version (`int[26]`, `+1` and `-1`).
- [ ] 49 Group Anagrams: write the counting key (`int[26]` and `Arrays.toString`).
- [ ] 347 Top K Frequent Elements: write the min-heap with a maximum of `k` numbers (O(n log k)).
- [ ] 560 Subarray Sum Equals K: I did it again from memory, with one error (`+ 1`, not `+ val`). Next time, test `[1, -1, 1]` with k = 1 before I submit.
- [ ] 523 Continuous Subarray Sum: solve it again from an empty editor. Test `[2, 4]` with k = 6 and `[5, 0, 0, 0]` with k = 3. Then solve 974 Subarray Sums Divisible by K.
- [ ] 238 Product of Array Except Self: write the version with one array and no `if`. Start the two products at 1.
- [ ] 2672 Number of Adjacent Elements With the Same Color: solve it again from an empty editor. Test a query that paints the same color again.
- [ ] 155 Min Stack: write the version with two `int[]` arrays and one `top` index. Test: pop to empty, then push.
- [ ] 739 Daily Temperatures: write the `int[]` stack version. Then solve 496 Next Greater Element I with the same stack.
- [ ] 503 Next Greater Element II: write the `int[]` stack version. Answer the loop checklist before you write each loop.
- [ ] 703 Kth Largest Element in a Stream: write the short version: `add`, then `if (size() > k) poll()`. Then solve 215 with the same heap.
- [ ] 303 Range Sum Query - Immutable: write the `int[]` version with `nums.length + 1` slots.
- [ ] 724 Find Pivot Index: write the total-sum version with one `int before`. Then solve 1991 Find the Middle Index in Array.
- [ ] 496 Next Greater Element I: trace the example by hand before you code. Then solve 901 Online Stock Span.
- [ ] 901 Online Stock Span: put the condition in the `while`. Then solve 1475 Final Prices With a Special Discount in a Shop.
- [ ] 1046 Last Stone Weight: write it with `Collections.reverseOrder()` and without `Math.abs`. Then solve 215 Kth Largest Element in an Array.
- [ ] 973 K Closest Points to Origin: write the max-heap version with a maximum of k points (O(n log k)). Test `[[1,0],[0,1],[3,3]]`, k = 3.
- [ ] 853 Car Fleet: solve version 1 again from an empty editor on Jan 1–2. Before each comparison, say in words which car is in front and which car is behind.
- [ ] 402 Remove K Digits: solve it again from an empty editor on Jan 2–3. Use only `push`, `peek` and `pop`, and remove the leftover k from the top.
- [ ] 621 Task Scheduler: write the formula version.
- [ ] 767 Reorganize String: write the O(n) version with the even positions. Then solve 1054 Distant Barcodes.
- [ ] Solve 3 problems again from an empty editor after some days (1 / 3: 206 Reverse Linked List ✓).

## How I practice

1. Ask for **weak hints**, not for solutions.
2. If the output is wrong, **trace the code on paper**. Make a table that shows all variables after each step.
3. Before you write code, write one sentence that tells what each pointer, variable or stored sum **means**. Example (724): "`before[i]` is the sum of the numbers before i, without `nums[i]`".
4. Make test cases: an empty input, one element, all elements the same, duplicates, and the largest values.
5. Set a time limit. Work for 15–20 minutes before you ask for help.
6. **Loop checklist.** Before you write a loop, answer these 5 questions:
   - What do I do again and again, and how many times? See [What to loop](#what-to-loop).
   - What does one pass do? Write it in one sentence.
   - Which line makes the loop stop? Each pass of a `while` loop must change a value that its condition reads. For a stack, that is a pop.
   - Does the body change a value that the condition reads? `i < stack.size()` with a pop inside stops in the middle.
   - What happens to the items that the loop never answers? Fill them before the loop, or after the loop.

   Then trace the loop on 4 small inputs: one item, all items equal, an input with a "not found" answer, and an input where a count can be more than 1 (560: `[1, -1, 1]`, k = 1).
7. **Read the limits before I code.** They tell me how fast the code must be, which type to use, and which cases I can skip. See [Reading the limits](#reading-the-limits).
8. **Start from the template and the cards.** Before a new problem, read the template of its group in [TEMPLATES.md](TEMPLATES.md) and the cards of its family in [CARDS.md](CARDS.md). After you solve it, add what changes, or its core code, to the template, and write its card.
