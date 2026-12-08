# LeetCode Notes

My LeetCode practice in Java. The problems are in groups. Each group is a **problem family**.

```
problem-family/
├── 0015-3sum.java        ← my solution, paste-ready for LeetCode
├── 0016-3sum-closest.java
└── README.md             ← the general solution for the family + notes per problem
```

Each `.java` file is one LeetCode submission (`class Solution`). You can paste each file directly into LeetCode. All files use the same class name. Compile them one at a time.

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
| 20 | Valid Parentheses | Easy | [parentheses](parentheses/) | stack |
| 21 | Merge Two Sorted Lists | Easy | [merge-sorted](merge-sorted/) | connect the node, then move the pointer |
| 26 | Remove Duplicates from Sorted Array | Easy | [remove-in-place](remove-in-place/) | read and write pointers |
| 27 | Remove Element | Easy | [remove-in-place](remove-in-place/) | read and write pointers |
| 28 | Find the Index of the First Occurrence in a String | Easy | [string-search](string-search/) | fixed-size window |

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

| If the problem contains these words | Use |
|---|---|
| substring, subarray, longest, shortest, at most K | sliding window |
| sorted, pair, palindrome, two lines | two pointers from the two ends |
| in place, O(1) extra space | read and write pointers |
| subarray sum with negative numbers | prefix sum + hashmap |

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
- [ ] Solve 3 problems again from an empty editor after some days.

## How I practice

1. Ask for **weak hints**, not for solutions.
2. If the output is wrong, **trace the code on paper**. Make a table that shows all variables after each step.
3. Before you write code, write one sentence that tells what each pointer or variable **means**.
4. Make test cases: an empty input, one element, all elements the same, duplicates, and the largest values.
5. Set a time limit. Work for 15–20 minutes before you ask for help.
