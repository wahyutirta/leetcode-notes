# Combinations

## General solution

When you don't know **how many** nested loops you need (one per digit, one per position, ...), there are two ways:

1. **Build round by round:** keep a list of partial answers. Each round, make every partial answer one step longer in every possible way. The number of rounds replaces the number of loops.
2. **Backtracking:** recursion does "one loop per level" for any number of levels. Add a choice, go one level deeper, then undo the choice.

```
"23":
start:        [""]
after '2':    [a, b, c]
after '3':    [ad, ae, af, bd, be, bf, cd, ce, cf]
```

Every string from the last round (row) × every letter of this digit (column) = one new, longer string.

---

## 17. Letter Combinations of a Phone Number (Medium) — `0017-letter-combinations-of-a-phone-number.java`

https://leetcode.com/problems/letter-combinations-of-a-phone-number/

**Idea:** build round by round with 3 loops: digits → strings so far → letters. A new list each round, so you never add to the list you're looping over.

**Complexity:** O(4ⁿ × n) time and space: the size of the output itself.

**Traps I hit:**
- `new List<>()`: `List` is an interface → `new ArrayList<>()`.
- `Map<char, ...>`: generic types need objects → `Map<Character, ...>`. `char[]` as a value is fine (arrays are objects).
- For-each does not work on a `String` → `toCharArray()` or `charAt(i)`.
- A `char[]` is not a `List<Character>`, and Java won't convert it.
- `Map.of` takes at most 10 pairs and can't be changed later. (`HashMap` + `put` has no limit.)
- Empty input → `[]`, not `[""]`.
- A first version handled exactly 2 digits with 2 fixed loops.

**Next:** the backtracking version with one `StringBuilder` (append a letter, recurse, `deleteCharAt`). It only creates a `String` when a combination is complete.
