# LeetCode Notes

My LeetCode practice in Java (with a Python version of every solution). The problems are in groups. Each group is a **problem family**.

```
problem-family/
├── 0015-3sum.java        ← my solution, paste-ready for LeetCode
├── 0015-3sum.py          ← the same solution in Python 3, with tests
├── 0016-3sum-closest.java
├── 0016-3sum-closest.py
└── README.md             ← the general solution for the family + notes per problem
```

Each `.java` file is one LeetCode submission (`class Solution`). You can paste each file directly into LeetCode. All files use the same class name. Compile them one at a time.

Each `.py` file is the same solution, step by step, in Python 3. Paste its `class Solution` into LeetCode, or run the file to run its tests: `python3 sums/0015-3sum.py`.

**Language:** The text in this repository follows the rules of ASD-STE100 Simplified Technical English (STE). Each sentence is short and has one instruction or one fact. Each word refers to one thing only. Java names, LeetCode names and code are technical names. They are not changed.

**Sections in each family README:**
- **General solution:** the method for all problems in the family.
- **Method:** how my solution works.
- **Complexity:** time and space.
- **Errors that I made:** the errors that I found during my work, and how to prevent them.
- **Improvements** and **Next step:** what to do when I solve the problem again.

## Problems

| # | Problem | Difficulty | Family | Method |
|---|---|---|---|---|
| 1 | Two Sum | Easy | [sums](sums/) | examine all pairs (next step: HashMap, O(n)) |
| 2 | Add Two Numbers | Medium | [add-numbers](add-numbers/) | add one digit at a time, with a carry |
| 3 | Longest Substring Without Repeating Characters | Medium | [sliding-window](sliding-window/) | move `right` forward; if a character repeats, move `left` forward |
| 4 | Median of Two Sorted Arrays | Hard | [merge-sorted](merge-sorted/) | merge walk, keep `prev` and `curr` |
| 5 | Longest Palindromic Substring | Medium | [palindrome](palindrome/) | expand from each center (odd and even length) |
| 6 | Zigzag Conversion | Medium | [zigzag](zigzag/) | row cycle of `2 × numRows − 2` |
| 9 | Palindrome Number | Easy | [palindrome](palindrome/) | compare the first and the last digit with `/` and `%` |
| 12 | Integer to Roman | Medium | [roman-numerals](roman-numerals/) | one digit at a time, with (one, five, ten) letters |
| 13 | Roman to Integer | Easy | [roman-numerals](roman-numerals/) | if a symbol is smaller than the next symbol, subtract it |
| 15 | 3Sum | Medium | [sums](sums/) | sort, hold 1 number, two pointers |
| 16 | 3Sum Closest | Medium | [sums](sums/) | sort, hold 1 number, two pointers |
| 17 | Letter Combinations of a Phone Number | Medium | [combinations](combinations/) | make the results one digit longer in each round |
| 18 | 4Sum | Medium | [sums](sums/) | sort, hold 2 numbers, two pointers, `long` |
| 19 | Remove Nth Node From End of List | Medium | [linked-list-two-pointers](linked-list-two-pointers/) | dummy node + two pointers `n + 1` apart |
| 20 | Valid Parentheses | Easy | [parentheses](parentheses/) | stack |
| 21 | Merge Two Sorted Lists | Easy | [merge-sorted](merge-sorted/) | connect the node, then move the pointer |
| 26 | Remove Duplicates from Sorted Array | Easy | [remove-in-place](remove-in-place/) | read and write pointers |
| 27 | Remove Element | Easy | [remove-in-place](remove-in-place/) | read and write pointers |
| 28 | Find the Index of the First Occurrence in a String | Easy | [string-search](string-search/) | fixed-size window |
| 35 | Search Insert Position | Easy | [binary-search](binary-search/) | recursive halving on slices (next: `low` / `high`, O(log n)) |
| 206 | Reverse Linked List | Easy | [reverse-linked-list](reverse-linked-list/) | bookmark, flip, move `prev`, move `curr` |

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
- Sums with negative numbers: a sliding window does not work. Use prefix sum + hashmap.

**Binary search** (sorted data, find / insert position, O(log n)): `low = 0`, `high = n − 1`, `while (low <= high)`, `mid = low + (high − low) / 2`. Too small → `low = mid + 1`, too big → `high = mid − 1`. Not found → `low` is the insert position. Move the indices, don't slice: slices copy (O(n)) and need offsets.

**Linked lists** (only `head` is given):
- reverse: bookmark `next`, flip `curr.next = prev`, move `prev`, move `curr`; return `prev`
- to remove a node, stand on the node **before** it; a dummy node in front of `head` covers the head; return `dummy.next`
- k-th from the end: the front pointer goes ahead first, then both move until the front is `null`
- middle / cycle: `slow` moves 1, `fast` moves 2

| If the problem contains these words | Use |
|---|---|
| substring, subarray, longest, shortest, at most K | sliding window |
| sorted, pair, palindrome, two lines | two pointers from the two ends |
| in place, O(1) extra space | read and write pointers |
| subarray sum with negative numbers | prefix sum + hashmap |
| sorted + find / insert position, O(log n) | binary search with `low` / `high` |
| linked list: k-th from the end, middle, cycle | two pointers (gap, or slow / fast) |
| linked list: the head may be removed or change | dummy node |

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
- `var` replaces the type. Write `var x = ...` or `int[] x = ...`. Do not write `var int[] x`.
- `String(...)` is not a method. Use `String.valueOf(...)`.
- `String` has no `append` method. Arrays have no `join()` method. Use `String.join`.
- `System.out.println` does not format text. Use `printf`. Remove the debug output before you submit.
- If a `while (true)` loop has no `break`, the code after the loop is an "unreachable statement".
- If Java unboxes an `Integer` that is `null` (for example, from `map.get`), it throws `NullPointerException`.
- `Arrays.fill(arr, new StringBuilder())` puts **one** builder in all slots. All slots share this builder.
- `Arrays.copyOfRange` copies: recursion on slices is O(n), not O(log n). Indices inside a slice start again at 0: add the slice's start index to get the real position.
- `(low + high) / 2` can overflow on huge arrays: `low + (high - low) / 2`.
- Linked lists: save `curr.next` before overwriting it, or the rest of the list is lost.
- A pointer can't stand before `head`: use a dummy node when the head can be removed.
- Start counters at their real value: a gap counter that starts at `1` for a gap of `0` is off by one everywhere.

## Java → Python notes

Every `.py` file follows its `.java` file step by step. What changes:
- `/` on `int`s → `//`. Python's `/` always gives a float (that's what 4 Median wants).
- Python `int`s never overflow, so there are no `long` casts (4Sum). The overflow traps above still matter in Java.
- With negative numbers, `//` and `%` round toward minus infinity in Python (`-7 // 2 == -4`), but toward zero in Java (`-7 / 2 == -3`).
- `nums[a:b]` copies like `Arrays.copyOfRange(nums, a, b)`, and it also excludes `b`.
- `null` → `None` (check with `is None`); `&&` / `||` / `!` → `and` / `or` / `not`.
- `HashMap` → `dict`, `HashSet` → `set`, `ArrayList` → `list`, `Stack` → `list` with `append` / `pop`, `StringBuilder` → a list of parts + `"".join(...)`.
- No `char` type: `s[i]` is a 1-letter string. `ord(c)` / `chr(n)` convert to and from character codes.
- No method overloading: the 4-argument `intToRoman` helper (12) is `digit_to_roman` in Python.
- `for i in range(n)` replaces `for (int i = 0; i < n; i++)`. A `while` loop with `continue` has the same trap as in Java: nothing increments for you.
- After `for (j = 0; j < n; j++)` ends, Java's `j` is `n`. After `for j in range(n)`, Python's `j` is `n - 1` (and is not set at all when `n == 0`). Code that checks `j == n` after the loop (28) needs a `while` loop in Python.

## Problems to do again

- [ ] 1 Two Sum: write the O(n) `HashMap` version.
- [ ] 2 Add Two Numbers: use a dummy node and an `int carry`.
- [ ] 3 Longest Substring: use a `boolean[128]`. Then write the version that moves `left` directly.
- [ ] 5 Longest Palindromic Substring: record only the indices. Call `substring` one time at the end.
- [ ] 11 Container With Most Water: write the solution myself. I only read the two-pointer proof.
- [ ] 14 Longest Common Prefix: complete the solution.
- [ ] 4 Median: write the O(log(m + n)) binary search on the cut.
- [ ] 6 Zigzag: write the O(n) version that jumps directly to each index.
- [ ] 17 Letter Combinations: write the backtracking version with one `StringBuilder`.
- [ ] 21 Merge Two Lists: write the dummy node version.
- [ ] 18 4Sum: early exits (smallest / biggest possible sum)
- [ ] 19 Remove Nth Node: the two-loop version without a counter
- [ ] 35 Search Insert Position: the `low` / `high` O(log n) version
- [ ] 206 Reverse Linked List: the recursive version
- [ ] Solve 3 problems again from an empty editor after some days (1 / 3: 206 Reverse Linked List ✓).

## How I practice

1. Ask for **weak hints**, not for solutions.
2. If the output is wrong, **trace the code on paper**. Make a table that shows all variables after each step.
3. Before you write code, write one sentence that tells what each pointer or variable **means**.
4. Make test cases: an empty input, one element, all elements the same, duplicates, and the largest values.
5. Set a time limit. Work for 15–20 minutes before you ask for help.
