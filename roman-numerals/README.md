# Roman numerals

## General solution

To read a Roman numeral, add the values of its symbols. There are six exceptions. In these pairs, a smaller symbol comes **before** a larger symbol: `IV` 4, `IX` 9, `XL` 40, `XC` 90, `CD` 400, `CM` 900.

- **Integer to Roman:** Convert the number one position at a time: thousands, hundreds, tens, ones. All positions use the same pattern with different letters.
- **Roman to Integer:** Add each symbol. But if a symbol is smaller than the next symbol, **subtract** it.

Digit pattern, with `(one, five, ten)` = `(I, V, X)`, `(X, L, C)`, `(C, D, M)`:

| Digit | Pattern | Hundreds example |
|---|---|---|
| 0 | no letters | `""` |
| 1–3 | one × d | 300 → `CCC` |
| 4 | one + five | 400 → `CD` |
| 5–8 | five + one × (d − 5) | 700 → `DCC` |
| 9 | one + ten | 900 → `CM` |

The maximum input is 3999. Thus, the two methods are O(1) / O(length).

---

## 12. Integer to Roman (Medium) — `0012-integer-to-roman.java` · `0012-integer-to-roman.py`

https://leetcode.com/problems/integer-to-roman/

**Method:** Find each digit with `/`, and keep the part that remains with `%`. Then convert the digit with the digit pattern above.

**Errors that I made:**
- I used `/` and `%` in the wrong positions. `1994 / 1000 = 1` gives the digit. `1994 % 1000 = 994` keeps the part that remains.
- `x % 1` is always 0.
- `appendSmall(res, s, n--)` sends the **old** value of `n`. The result is infinite recursion. Use `n - 1`.
- I forgot the digits 6, 7 and 8 (`VI`, `VII`, `VIII`).

**Improvements:**
- Use a `StringBuilder` for `result`. Make it one time, use `append`, and call `toString()` one time at the end.
- Replace the recursion in `appendSmall` with a loop, or with `one.repeat(n)` (Java 11 and later).
- Change the name of the helper with 4 arguments to `digitToRoman`. Two methods with the name `intToRoman` are not clear.
- Other method: use a list of 13 value/symbol pairs (1000 `M`, 900 `CM`, 500 `D`, ... 1 `I`). Always take the largest value that is not larger than the number that remains.

## 13. Roman to Integer (Easy) — `0013-roman-to-integer.java` · `0013-roman-to-integer.py`

https://leetcode.com/problems/roman-to-integer/

**Method:** Compare each symbol with the next symbol. If it is smaller, it is a negative value. Always add the last symbol.

**Errors that I made:**
- Statements like `map.add(...)` cannot be directly in the class body. Also, `HashMap` has `put`, not `add`. I used `Map.of(...)`.
- Do not put a comma after the last argument of `Map.of(...)`.
- For `IV`, I returned `next - current`. This counted `V` two times (4 + 5 = 9). Each step must return only **its own** symbol, as + or −.

**Improvements:**
- Use `Map<Character, Integer>` with `'I'` keys. Then you do not need `String.valueOf` for each symbol. A `switch`, or an `int[128]` with `char` indexes, is faster.
- Make the map `private static final`. Then the class has one shared copy.
- In `helper`, find the value of the current symbol one time, at the top.
