# Math and simulation

## General solution

These problems need no special data structure. Do the steps of the problem exactly, with integer arithmetic. Most errors come from `/` and `%`, and from special cases.

**Digits with `/` and `%`** (7, 9, 12). You can read digits with arithmetic. You do not have to change the number into a `String`:

- Last digit: `x % 10`
- Remove the last digit: `x / 10`
- First digit: `x / power`. `power` is the largest power of 10 that is not larger than `x` (`12321` → `10000`).
- Remove the first digit: `x % power`

Digits are `int` values. Compare them with `==`.

To compare the two ends of a number (9), compare the first and the last digit. Then remove the two digits, and continue to the center.

**Make a number from digits** (7, 8). Add each new digit at the right end: `result = result * 10 + digit`. A `char` is a number code. Thus, `c - '0'` is the value of the digit `c`.

**Stay in the `int` range** (7, 8). An `int` is from −2,147,483,648 to 2,147,483,647. The range is not symmetric: `-(-2147483648)` does not fit in an `int`. Two methods:
- Calculate in a `long`, and compare the value with `Integer.MAX_VALUE` and `Integer.MIN_VALUE` after each digit. Stop as soon as the value is outside the range. Then the `long` itself cannot overflow.
- Without `long`, examine the value **before** the multiplication. If `result > Integer.MAX_VALUE / 10`, then `result * 10` is too large. If `result == Integer.MAX_VALUE / 10`, the next digit must not be larger than 7. For negative values, use `Integer.MIN_VALUE / 10` and the digit 8.

If the value is outside the range, 7 returns 0, and 8 returns the nearest limit (clamp).

**One digit at a time, with a carry** (2, in [linked-list](../linked-list/)). Add the numbers **one digit at a time, with a carry**. This is the same as column addition on paper:

- `sum = digit1 + digit2 + carry`
- The digit to keep: `sum % 10`
- The new carry: `sum / 10` (0 or 1)
- Continue while **one of the numbers** has digits, **or** while the carry is not 0.

Do not convert all of the input into an `int` or `long`. The numbers can be too long. In 2 Add Two Numbers, they can have a maximum of 100 digits.

The same method works for Add Binary (`% 2`, `/ 2`), Add Strings, and Plus One.

**Cycles** (6). The row pattern repeats in **cycles** of `2 × numRows − 2` characters. For `numRows = 4`, the cycle length is 6:

```
row 0:  step 0                     (step 6 = next cycle)
row 1:  step 1             step 5
row 2:  step 2     step 4
row 3:  step 3
```

For position `i`, `step = i % cycle`:
- **Down** direction (`step < numRows`): row = `step`.
- **Up** direction: row = `cycle − step`. This is the number of steps that remain until the top.

`numRows = 1` is a special case. The cycle length is 0, and `% 0` causes a crash.

**Roman numerals** (12, 13). To read a Roman numeral, add the values of its symbols. There are six exceptions. In these pairs, a smaller symbol comes **before** a larger symbol: `IV` 4, `IX` 9, `XL` 40, `XC` 90, `CD` 400, `CM` 900.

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

## 6. Zigzag Conversion (Medium) — `0006-zigzag-conversion.java` · `0006-zigzag-conversion.py`

https://leetcode.com/problems/zigzag-conversion/

**Method:** The row of each character comes from `i % cycle` (see **Cycles** above). Fill a `char[]` **one row at a time**: for each row `r`, read the full string, and copy each character that is in row `r` into the next empty position (`pos`).

**Visualization:** `s = "PAYPALISHIRING"`, `numRows = 3`. Thus, `cycle = 2 × 3 − 2 = 4`.

```text
i      0  1  2  3  4  5  6  7  8  9  10 11 12 13
char   P  A  Y  P  A  L  I  S  H  I  R  I  N  G
step   0  1  2  3  0  1  2  3  0  1  2  3  0  1      step = i % 4
row    0  1  2  1  0  1  2  1  0  1  2  1  0  1      step < 3 ? step : 4 − step

pass r = 0:  P A H N            → fullRes = "PAHN"
pass r = 1:  A P L S I I G      → fullRes = "PAHNAPLSIIG"
pass r = 2:  Y I R              → fullRes = "PAHNAPLSIIGYIR"
```

**Why one row at a time:** In one pass, you cannot know the position of a character in the result. The position depends on the number of characters in the rows **above** it. You know this number only at the end.

**Complexity:** O(n × numRows) time. On LeetCode, this is a maximum of approximately 1,000 × 1,000. O(n) space for the output.

**Errors that I made:**
- `ArrayList.get(i)` on an empty list **throws** an exception. It never returns `null`. Only `Map.get` returns `null`. Make all rows first.
- An inner loop on `j` did nothing. Thus, the code added each character `numRows` times.
- Up direction: `step − numRows` is incorrect. Use `cycle − step`.
- `listResult.add(row)` adds at the **end**, not at index `row`.

**More errors (from my first attempt, in an earlier chat):**
- `i % numRows` only counts **up** (`0 1 2 0 1 2`). No modulo can count down again. Use `% cycle` to find the position. Then use `cycle − step` for the up direction.
- `i % cycle` alone gives positions up to `cycle − 1`. But the rows go only to `numRows − 1`. The result is `ArrayIndexOutOfBoundsException`.
- The cycle is the length of **one trip** down and up again. It is not `s.length()`. The string length sets only the number of trips.
- `String` has no `append` method. Arrays have no `join()` method. Use `String.join("", rows)`.
- If you do not fill the `String` rows, they are `null`. Then `String.join` writes the text `"null"`. Fill them first with `Arrays.fill(rows, "")`.
- Do not use `Arrays.fill` with `new StringBuilder()`. All rows then share **one** builder. Make one builder for each row in a loop.
- `[]String` is incorrect. Write `String[]`. `split()` needs an argument, and you do not need `split()`: `s.charAt(i)` reads all characters.

**Other methods:**
- **`String[]` rows (my first version):** `Arrays.fill(rows, "")`, then `rows[row] += s.charAt(i)` for each character, then `String.join("", rows)`. This method uses one pass, but `+=` copies the full row each time. `StringBuilder[]` prevents this copy.
- **One list for each row:** use `List<List<Character>>`, make the rows first, then `rows.get(row).add(c)`. Then join the rows. One pass, O(n).
- **Jump directly, O(n) without lists:** for each row `r` and each cycle start `c`, row `r` gets index `c + r`. Middle rows also get `c + cycle − r`. The code reads each character one time.
- `if (numRows >= s.length()) return s;` prevents empty passes.

## 7. Reverse Integer (Medium) — `0007-reverse-integer.java` · `0007-reverse-integer.py`

https://leetcode.com/problems/reverse-integer/

**Method (my version, with a string):** Make `carry` positive. Take the last digit with `% 10`, remove it with `/ 10`, and add the digit to the end of a string. Put `-` in front for a negative `x`. Read the string as a `long`. If the value is outside the `int` range, return 0.

**Visualization:** `x = -123`, then `x = 1534236469`.

```text
step   carry   remainder (carry % 10)   result (string)
start  123     -                        ""            carry = -123 * -1
1      12      3                        "3"
2      1       2                        "32"
3      0       1                        "321"
x < 0: "-321" → Long.parseLong → -321. It is in the int range: return -321.

x = 1534236469 → "9646324351" → 9,646,324,351 > 2,147,483,647: return 0.
```

**Complexity:** O(number of digits) time. The string uses O(number of digits) space.

**Errors that I made:**
- For a negative `x`, the loop condition `carry > 0` was false at the start. Thus, the result was the string `"-"`, and `Integer.parseInt("-")` throws `NumberFormatException`.
- `Integer.parseInt` throws `NumberFormatException` if the number does not fit in an `int` (`1534236469` reversed is `9646324351`). Read the string as a `long` first, and then compare.
- `final` is a Java keyword. You cannot use it as a variable name.
- An `int` variable can never be larger than 2,147,483,647. Thus, `if (intValue > 2_147_483_647)` is always false. Use a larger type for the check.
- `long` to `int` needs a cast: `(int) value`. Without it, Java gives the error "possible lossy conversion".
- `-2147483648 * -1` does not fit in an `int`. The result stays `-2147483648`. Thus, `carry` must be a `long`.
- My range check compared `x`, not the reversed number. Test: `-1563847412`.
- `while (carry != 0)` on a negative `carry` gives negative digits. The string becomes `"-3-2-1"`, and `Long.parseLong` cannot read it.

**Improvements:**
- `x > upper` and `x < lower` can never be true, because `x` is an `int`. Keep only `x == 0`.
- Use `Integer.MAX_VALUE` and `Integer.MIN_VALUE`, not the numbers.
- Change the empty `if` blocks: `if (carry < 0) { carry = carry * -1; }`.
- Do not read the string two times. After the check, return `(int) finalSolution`.
- Declare `remainder` in the loop. (I removed the debug `printf` from this file. Remove it before you submit.)

**Next step:** Make the number without a string: `result = result * 10 + digit`. `%` keeps the sign (`-123 % 10` is `-3`). Thus, a negative `x` gives negative digits, and the result stays negative. You do not need the sign code. The problem also says that you cannot store 64-bit numbers. Thus, use the check before the multiplication (see the general solution), not a `long`.

## 8. String to Integer (atoi) (Medium) — `0008-string-to-integer-atoi.java` · `0008-string-to-integer-atoi.py`

https://leetcode.com/problems/string-to-integer-atoi/

**Method:** Remove the spaces at the start. If the first character is `+` or `-`, record the sign. Then read the digits until a character is not a digit: `result = result * 10 + (c - '0')`. After each digit, apply the sign and compare with the `int` range. If the value is outside the range, stop and return the nearest limit (clamp).

**Visualization:** `s = "   -91283472332"`. After `strip()`: `"-91283472332"`.

```text
i   char  action           result        signed value   in the int range?
0   '-'   sign = -1        0             0              -
1   '9'   0 * 10 + 9       9             -9             yes
2   '1'   9 * 10 + 1       91            -91            yes
...
9   '3'                    912834723     -912834723     yes
10  '3'                    9128347233    -9128347233    no: return Integer.MIN_VALUE
```

The method stops at `i = 10`, and it does not read the last digit. Thus, `result` stays far below the `long` limit, also for a very long input.

**Complexity:** O(n) time. `strip()` makes a copy: O(n) space.

**Errors that I made:**
- I did not know how to get a number from a character. A `char` is a number code: `c - '0'` gives the value of the digit.
- `return int (result * sign);` is not a cast. Write `(int) (result * sign)`.
- `(int) result * sign` casts only `result`. The product is a `long` again, and Java gives the error "possible lossy conversion". Put the full expression in parentheses.
- The `MIN_VALUE` check used `>`. Thus, `"-42"` returned `Integer.MIN_VALUE`. Clamp only if the value is **less** than the minimum.
- I clamped only after the loop. For `"9223372036854775808"`, the `long` overflows in the loop before the check. Do the check in the loop, after each digit.
- In the loop, I compared `result` without the sign. Thus, `"-91283472332"` returned `Integer.MAX_VALUE`. Compare the signed value.
- `-2147483648` is in the range, but `2147483648` is not. Apply the sign before the check.
- I called the helper with one argument, but it has two parameters. Also, the helper returned a `long` as an `int`.
- I compared `result` (no sign) with the result of the helper (with sign): `4 != -4` returned early for `"-42"`.
- Here, `long` is permitted. 7 is different: it says that you cannot store 64-bit numbers.

**Improvements:**
- The cast in `return (int) numInBand(...)` is not necessary. The helper already returns an `int`.
- `sign == 0` can never occur. `sign` is always 1 or -1. Thus, `input * sign` is sufficient.
- The loop calls `numInBand` two times with the same arguments. Call it one time, and keep the value in a variable.
- Do not use `strip()`. Move an index past the spaces in the original string. Then the method makes no copy.
- Use `'0'` directly, or a `static final` constant, not an instance field.

**Next step:** Solve it without `long`: use the check before the multiplication (see the general solution).

## 9. Palindrome Number (Easy) — `0009-palindrome-number.java` · `0009-palindrome-number.py`

https://leetcode.com/problems/palindrome-number/

**Method:** Find `power` one time. In each step, compare the first digit (`x / power`) and the last digit (`x % 10`), then remove the two digits: `x = (x % power) / 10` and `power = power / 100`. A negative number is never a palindrome.

**Visualization:** `x = 1221` gives `power = 1000`. The second example shows why you calculate `power` only one time.

```text
x       power   first (x / power)  last (x % 10)  next x = (x % power) / 10
1221    1000    1                  1              221 / 10 = 22
22      10      2                  2              2 / 10 = 0
0       0       power is 0: stop. Result: true.

10021   10000   1                  1              21 / 10 = 2
2       100     0                  2              0 != 2: false
```

**Complexity:** O(number of digits) time, O(1) space.

**Errors that I made:**
- `x % 11 == 0` works only for numbers with 2 digits. `131` is a palindrome, but 11 does not divide it. 11 divides `132`, but `132` is not a palindrome.
- **Calculate the power one time.** If you calculate it again from the shorter `x`, the zeros in the middle are lost. For example, `10021` becomes `2`, and `2` looks like a palindrome.
- If you stop when `x < 10`, you get the same problem. Stop when `power` is 0.
- Each step removes two digits. Use `power / 100`, not `/ 10`.
- `>` or `>=` in the power loop: `101 / 10 = 10`, and `10 > 10` is false. The loop stopped one step too early.
- `result` started as `false`, and the code never set it to `true`.
- If you increase `power` with `power * 10 <= x`, the multiplication can cause an overflow. Use `power <= x / 10`.

**Other method (more frequent in interviews):** Reverse only **half** of the number. Make `rev` from the last digits until `rev >= x`. Then compare `x == rev` for an even length, or `x == rev / 10` for an odd length. For an odd length, the middle digit is not important. If a number ends in `0`, return `false` immediately. The exception is `0`, which is a palindrome.

## 12. Integer to Roman (Medium) — `0012-integer-to-roman.java` · `0012-integer-to-roman.py`

https://leetcode.com/problems/integer-to-roman/

**Method:** Find each digit with `/`, and keep the part that remains with `%`. Then convert the digit with the digit pattern above, with the letters of its position.

**Visualization:** `num = 3749`.

```text
position   digit  remainder  (one, five, ten)  branch in intToRoman(digit, ...)  letters
thousands  3      749        (M, M, M)         digit < 5: one × 3                MMM
hundreds   7      49         (C, D, M)         digit > 5: five + one × 2         DCC
tens       4      9          (X, L, C)         digit % 5 == 4, digit 4: one+five XL
ones       9      -          (I, V, X)         digit % 5 == 4, digit 9: one+ten  IX
result: MMM + DCC + XL + IX = MMMDCCXLIX
```

**Complexity:** O(1) time and space. The input is a maximum of 3999. Thus, the result has a maximum of 15 letters.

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

**Visualization:** `s = "MCMXCIV"`.

```text
i  symbol  next  helper returns        num
0  M       C     +1000                 1000
1  C       M     -100   (C < M)        900
2  M       X     +1000                 1900
3  X       C     -10    (X < C)        1890
4  C       I     +100                  1990
5  I       V     -1     (I < V)        1989
6  V       -     +5     (last symbol)  1994
```

**Complexity:** O(n) time, O(1) space. `n` is the length of `s`.

**Errors that I made:**
- Statements like `map.add(...)` cannot be directly in the class body. Also, `HashMap` has `put`, not `add`. I used `Map.of(...)`.
- Do not put a comma after the last argument of `Map.of(...)`.
- For `IV`, I returned `next - current`. This counted `V` two times (4 + 5 = 9). Each step must return only **its own** symbol, as + or −.

**Improvements:**
- Use `Map<Character, Integer>` with `'I'` keys. Then you do not need `String.valueOf` for each symbol. A `switch`, or an `int[128]` with `char` indexes, is faster.
- Make the map `private static final`. Then the class has one shared copy.
- In `helper`, find the value of the current symbol one time, at the top.
