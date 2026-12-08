# LeetCode Notes

My LeetCode practice in Java, grouped by **problem family**.

```
problem-family/
├── 0015-3sum.java        ← my solution, paste-ready for LeetCode
├── 0016-3sum-closest.java
└── README.md             ← the general solution for the family + notes per problem
```

Each `.java` file is one standalone LeetCode submission (`class Solution`). Compile them one at a time: they all use the same class name.

## Problems

| # | Problem | Difficulty | Family | Key idea |
|---|---|---|---|---|
| 1 | Two Sum | Easy | [sums](sums/) | check every pair (next: HashMap, O(n)) |
| 2 | Add Two Numbers | Medium | [add-numbers](add-numbers/) | digit by digit with carry |
| 3 | Longest Substring Without Repeating Characters | Medium | [sliding-window](sliding-window/) | grow right, shrink left on a duplicate |
| 4 | Median of Two Sorted Arrays | Hard | [merge-sorted](merge-sorted/) | merge walk, keep `prev` / `curr` |
| 5 | Longest Palindromic Substring | Medium | [palindrome](palindrome/) | expand from each center (odd + even) |
| 6 | Zigzag Conversion | Medium | [zigzag](zigzag/) | row cycle of `2 × numRows − 2` |
| 9 | Palindrome Number | Easy | [palindrome](palindrome/) | compare first / last digit with `/` and `%` |
| 12 | Integer to Roman | Medium | [roman-numerals](roman-numerals/) | digit by digit, (one, five, ten) letters |
| 13 | Roman to Integer | Easy | [roman-numerals](roman-numerals/) | smaller than next → subtract |
| 15 | 3Sum | Medium | [sums](sums/) | sort + fix 1 + two pointers |
| 16 | 3Sum Closest | Medium | [sums](sums/) | sort + fix 1 + two pointers |
| 17 | Letter Combinations of a Phone Number | Medium | [combinations](combinations/) | build round by round |
| 18 | 4Sum | Medium | [sums](sums/) | sort + fix 2 + two pointers, `long` |
| 20 | Valid Parentheses | Easy | [parentheses](parentheses/) | stack |
| 21 | Merge Two Sorted Lists | Easy | [merge-sorted](merge-sorted/) | link first, then move |
| 26 | Remove Duplicates from Sorted Array | Easy | [remove-in-place](remove-in-place/) | read / write pointers |
| 27 | Remove Element | Easy | [remove-in-place](remove-in-place/) | read / write pointers |
| 28 | Find the Index of the First Occurrence in a String | Easy | [string-search](string-search/) | fixed-size window |

## Patterns cheat sheet

**Two pointers, opposite ends** (sorted array, pairs):
`l = 0`, `r = n − 1`. Sum too small → `l++`, too big → `r--`. Needs sorted data. Used in 3Sum, 3Sum Closest, 4Sum, Container With Most Water (move the shorter line).

**Two pointers, read / write** (in-place, O(1) space):
`j` reads everything, `i` is where the next kept value goes. "Write, then move" → return `i`. "Move, then write" → return `i + 1`.

**Sliding window** (contiguous subarray / substring, "longest", "shortest", "at most K"):
- fixed size `k`: add the new element, remove `nums[r − k]`
- longest valid: grow `r`; **while invalid**, shrink `l`
- shortest valid: grow `r`; **while valid**, record, then shrink `l`
- does not work for sums with negative numbers → prefix sum + hashmap

| If the problem says... | Try |
|---|---|
| substring, subarray, longest, shortest, at most K | sliding window |
| sorted, pair, palindrome, two lines | two pointers from both ends |
| in-place, O(1) extra space | read / write pointers |
| subarray sum with negative numbers | prefix sum + hashmap |

## Java gotchas I hit

- `==` on `String` / `Character` / `Integer` compares **objects**. Use `.equals()`, or make one side a primitive.
- `(long) a + b + c + d`: cast the **first** value. `long x = a + b + c + d;` overflows before storing.
- `Math.abs(Integer.MIN_VALUE)` is still negative, and `target - Integer.MAX_VALUE` can overflow. Start "best so far" with a real value.
- `continue` inside a `while` loop skips the `i++` at the bottom → infinite loop. Use `for`.
- `f(n--)` passes the **old** `n`.
- `&&` runs before `||`.
- `ArrayList.get(i)` on a missing index **throws** (`Map.get` returns `null`).
- `List` / `Map` are interfaces: `new ArrayList<>()`, `new HashMap<>()`. Generics need objects: `Character`, not `char`.
- For-each does not work on a `String`: use `toCharArray()` or `charAt(i)`.
- `"a"` is a `String`, `'a'` is a `char`. `{1, 2, 3}` only works when declaring an array variable; in a call use `new int[]{...}` or `List.of(...)`.
- `nums = other;` inside a method does not change the caller's array. Write into `nums[i]`.
- `Map.of` holds at most 10 pairs and can't be changed.
- `x / 1000` takes the leading digit, `x % 1000` keeps the rest. For a carry: `sum % 10` is the digit, `sum / 10` the carry.
- `substring(begin, end)` **excludes** `end`: to include index `right`, use `right + 1`.
- Put bounds checks **first** in `&&`: `right < s.length() && s.charAt(right) == ...`.
- `x % 0` throws `ArithmeticException`.
- `var` replaces the type: `var x = ...` or `int[] x = ...`, never `var int[] x`.
- `String(...)` is not a function: `String.valueOf(...)`. `String` has no `append`; arrays have no `join()` (use `String.join`).
- `System.out.println` doesn't format: use `printf`. Remove debug prints before submitting.
- Code after `while (true)` without a `break` is an "unreachable statement".
- Unboxing a `null` `Integer` (e.g. from `map.get`) throws `NullPointerException`.
- `Arrays.fill(arr, new StringBuilder())` puts **one shared** builder in every slot.

## To revisit

- [ ] 1 Two Sum: the O(n) `HashMap` version
- [ ] 2 Add Two Numbers: dummy node + `int carry`
- [ ] 3 Longest Substring: `boolean[128]`, then the "jump `left`" version
- [ ] 5 Longest Palindromic Substring: track indices, one `substring` at the end
- [ ] 11 Container With Most Water: write it myself (I only read the two-pointer proof)
- [ ] 14 Longest Common Prefix: unfinished
- [ ] 4 Median: O(log(m + n)) binary search on the cut
- [ ] 6 Zigzag: O(n) "jump" version
- [ ] 17 Letter Combinations: backtracking with one `StringBuilder`
- [ ] 21 Merge Two Lists: dummy node version
- [ ] Re-solve 3 problems from a blank editor a few days later

## How I practice

1. Ask for **weak hints**, not solutions.
2. When output is wrong, **trace on paper**: a table with every variable after every step.
3. Write one sentence for what each pointer / variable **means** before coding.
4. Make my own test cases: empty, one element, all the same, duplicates, biggest values.
5. Timebox: 15–20 minutes of real effort before asking.
