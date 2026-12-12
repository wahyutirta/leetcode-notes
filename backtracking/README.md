# Backtracking

## General solution

Sometimes you do not know **how many** nested loops are necessary. For example, you need one loop for each digit or one loop for each position. Use one of these two methods:

1. **Make the results one step longer in each round:** Keep a list of partial results. In each round, add each possible next step to each partial result. The number of rounds replaces the number of loops.
2. **Backtracking:** Recursion gives one loop for each level, for all quantities of levels. Add a choice, go one level down, then remove the choice.

```
"23":
start:        [""]
after '2':    [a, b, c]
after '3':    [ad, ae, af, bd, be, bf, cd, ce, cf]
```

Each new string is one string from the last round (row) plus one letter of the current digit (column).

Other problems with this method: 78 Subsets, 46 Permutations, 39 Combination Sum, 22 Generate Parentheses.

---

## 17. Letter Combinations of a Phone Number (Medium) — `0017-letter-combinations-of-a-phone-number.java` · `0017-letter-combinations-of-a-phone-number.py`

https://leetcode.com/problems/letter-combinations-of-a-phone-number/

**Method:** Make the results one digit longer in each round. Use 3 loops: the digits, then the strings from the last round, then the letters. Make a new list in each round. Do not add items to the list that the loop reads.

**Complexity:** O(4ⁿ × n) time and space. This is the size of the output.

**Errors that I made:**
- `new List<>()`: `List` is an interface. Use `new ArrayList<>()`.
- `Map<char, ...>`: generic types need objects. Use `Map<Character, ...>`. A `char[]` as a value is correct, because arrays are objects.
- For-each does not work on a `String`. Use `toCharArray()` or `charAt(i)`.
- A `char[]` is not a `List<Character>`. Java does not change one into the other.
- `Map.of` takes a maximum of 10 pairs. You cannot change it after you make it. `HashMap` with `put` has no limit.
- For an empty input, return `[]`, not `[""]`.
- My first version had 2 fixed loops. It worked only for exactly 2 digits.

**Next step:** Write the backtracking version with one `StringBuilder`. Append a letter, call the method again, then use `deleteCharAt`. This version makes a `String` only when a combination is complete.
