# Roman numerals

## General solution

Roman numerals are **additive**, except six pairs where a smaller symbol comes **before** a bigger one: `IV` 4, `IX` 9, `XL` 40, `XC` 90, `CD` 400, `CM` 900.

- **Integer → Roman:** handle the number one place at a time (thousands, hundreds, tens, ones). Every place uses the same pattern, only with different letters.
- **Roman → Integer:** add each symbol, but **subtract** it when it is smaller than the next symbol.

Digit pattern, with `(one, five, ten)` = `(I, V, X)`, `(X, L, C)`, `(C, D, M)`:

| Digit | Pattern | Hundreds example |
|---|---|---|
| 0 | nothing | `""` |
| 1–3 | one × d | 300 → `CCC` |
| 4 | one + five | 400 → `CD` |
| 5–8 | five + one × (d − 5) | 700 → `DCC` |
| 9 | one + ten | 900 → `CM` |

Input is at most 3999, so both are O(1) / O(length).

---

## 12. Integer to Roman (Medium) — `0012-integer-to-roman.java`

https://leetcode.com/problems/integer-to-roman/

**Idea:** take each digit with `/` and keep the rest with `%`, then convert it with the digit pattern above.

**Traps I hit:**
- `/` and `%` swapped: `1994 / 1000 = 1` takes the digit, `1994 % 1000 = 994` keeps the rest.
- `x % 1` is always 0.
- `appendSmall(res, s, n--)` passes the **old** `n` → infinite recursion. Use `n - 1`.
- Forgot digits 6, 7, 8 (`VI`, `VII`, `VIII`).

**Possible improvements:**
- Use a `StringBuilder` for `result`: create once, `append`, `toString()` once at the end.
- Replace the recursion in `appendSmall` with a loop, or `one.repeat(n)` (Java 11+).
- Rename the 4-argument helper to `digitToRoman`: two methods called `intToRoman` is confusing.
- Other approach: a list of 13 value/symbol pairs (1000 `M`, 900 `CM`, 500 `D`, ... 1 `I`); always take the biggest one that fits.

## 13. Roman to Integer (Easy) — `0013-roman-to-integer.java`

https://leetcode.com/problems/roman-to-integer/

**Idea:** compare each symbol with the next one. Smaller → it counts as negative. The last symbol is always added.

**Traps I hit:**
- Statements like `map.add(...)` cannot go directly in the class body, and `HashMap` has `put`, not `add`. Used `Map.of(...)` instead.
- No trailing comma after the last argument of `Map.of(...)`.
- Returning `next - current` for `IV` counted `V` twice (4 + 5 = 9). Each step should return only **its own** symbol, as + or −.

**Possible improvements:**
- `Map<Character, Integer>` with `'I'` keys → no `String.valueOf` for each symbol. A `switch`, or an `int[128]` indexed by `char`, is even faster.
- Make the map `private static final`: one shared copy for the class.
- Look up the current symbol once, at the top of `helper`.
