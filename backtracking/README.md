# Backtracking

**Template:** [Template J: backtracking](../TEMPLATES.md#template-j-backtracking) for 17 and 22. **Cards:** [Backtracking](../CARDS.md#backtracking).

## Tips

**If you do not know the number of nested loops, make each partial result one step longer in each round. Remove a partial result immediately when it cannot become a correct result.**

| The question | Do this |
|---|---|
| Find all letter combinations (17) | In each round, add each letter of the next digit to each string. |
| Find all valid strings (22) | In each round, add `(` and `)` to each string. Keep a string only if its sum is not less than 0 and not larger than the number of characters that remain. |

- Backtracking is the recursive form of the same method: add a choice, go one level down, then remove the choice.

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

**Remove partial results early.** If a partial result can never become a correct result, remove it in the round where this becomes clear. Then the method does not make the results that grow from it, and you do not have to examine the results at the end (22).

Other problems with this method: 78 Subsets, 46 Permutations, 39 Combination Sum.

---

## 17. Letter Combinations of a Phone Number (Medium) — `0017-letter-combinations-of-a-phone-number.java` · `0017-letter-combinations-of-a-phone-number.py`

**Takeaway:** Make the results one digit longer in each round.

https://leetcode.com/problems/letter-combinations-of-a-phone-number/

**Method:** Make the results one digit longer in each round. In each round, each string from the last round gets each letter of the current digit. Make a new list in each round, because a loop must not add items to the list that it reads.

**Visualization:** `digits = "23"`. Each round adds one level to the tree.

```text
                    ""                      start: [""]
          ┌─────────┼─────────┐
          a         b         c             round '2' (abc): [a, b, c]
        ┌─┼─┐     ┌─┼─┐     ┌─┼─┐
        d e f     d e f     d e f           round '3' (def)
       ad ae af  bd be bf  cd ce cf         result: 9 strings
```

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

## 22. Generate Parentheses (Medium) — `0022-generate-parentheses.java` · `0022-generate-parentheses.py`

**Takeaway:** Add `(` or `)` in each round. Keep a string only if its sum is between 0 and the number of characters that remain.

https://leetcode.com/problems/generate-parentheses/

**The meaning of `n`:** `n` is the number of pairs. Each result has `n` `(` and `n` `)`. Thus, its length is `2n`. For `n = 2`, the result is `["(())", "()()"]`.

**Method (my version, one round per character):** Start with `[""]`, and do `2n` rounds. In each round, each string from the last round tries `(` and `)`. Keep a new string only if it can still become valid: its sum (`(` is +1, `)` is −1) must be 0 or more, and not larger than the number of characters that remain.

**The two rules:**
- The sum must not be less than 0. A negative sum closes a `(` that was never opened.
- The sum must not be larger than the number of characters that remain (`2n − length`). If it is larger, the remaining characters cannot close all open brackets.

At the full length, no characters remain. Thus, the second rule makes the sum 0, and you do not have to examine the results at the end.

**Visualization:** `n = 2`. `limit` is the number of characters that remain (`2n − length`). ✗ means that the code removes the string.

```text
round 1:   "("    ")" ✗
round 2:   "(("   "()"
round 3:   "(((" ✗   "(()"   "()("   "())" ✗
round 4:   "(()(" ✗   "(())"   "()((" ✗   "()()"

round  string   sum  limit  result
1      (         1    3     keep
1      )        -1    3     ✗ (sum < 0)
2      ((        2    2     keep
2      ()        0    2     keep
3      (((       3    1     ✗ (sum > limit)
3      (()       1    1     keep
3      ()(       1    1     keep
3      ())      -1    1     ✗ (sum < 0)
4      (()(      2    0     ✗ (sum > limit)
4      (())      0    0     keep
4      ()((      2    0     ✗ (sum > limit)
4      ()()      0    0     keep
```

**Complexity:** The output has 1, 2, 5, 14, …, 1430 strings for `n` = 1 … 8 (the Catalan numbers). The method makes only strings that can still become valid. For each new string, it counts the sum again, in O(n).

**Other method:** Make all strings, and examine each string at the end with a counter (as in 20, but with one bracket type). This works for `n ≤ 8`, but most strings are not valid. For `n = 8`, the method makes 32,768 strings, and only 1,430 are valid.

**Errors that I made:**
- **The loop order was incorrect.** `for (char c ...)` was outside `for (String item ...)`, and `resultList` changed after each character. Thus, all strings got the same character, and the only result was `"()()"`. Make one new list in each round. Each string from the last round tries each character. This is the same structure as 17.
- **The number of rounds:** each round adds one character. Thus, use `2n` rounds, not `n`.
- **A rule that uses only the last character:** "after `)`, only `(`" lost `"(())"`, and it did not limit the number of `(`. Two strings with the same last character can need different decisions: `"(()"` + `)` is correct, but `"()"` + `)` is not. The rule must use the full string. The sum does this.
- **"The sum is 0 at each even length":** this removes `"(("`, and then `"(())"` is lost. The sum must be 0 only at the end.
- **`sum > n` is not sufficient.** The limit is the number of characters that remain, and this number becomes smaller as the string becomes longer. `"()(("` has a sum of 2, which is not more than `n = 2`. But no characters remain to close it.
- `item == ""` compares objects. Use `item.isEmpty()`.
- `resultList = tempResults;` was inside the `for (String item ...)` loop. Put it after that loop.
- Compile errors: a method cannot be inside another method. A method cannot use a local variable of another method. For-each does not work on a `String`. `Map<Characters, int>` is incorrect: use `Map<Character, Integer>`, and give the variable a name.

**Improvements:**
- Put the two checks in the caller: `if (sumTemp >= 0 && sumTemp <= 2 * n - tempString.length())`. Then `sumParenthesis` only calculates the sum. A sum method that returns `-1` to mean "remove" is not clear.
- `private final Map<Character, Integer> charValue = Map.of('(', 1, ')', -1);`. The code does not change the map. Thus, it does not need a `HashMap` copy.
- Keep the sum of each string together with the string. Then a new character only adds or subtracts 1, and you do not count the full string again.

**Next step:** Write the backtracking version. Add a character, call the method again, then remove the character. Send the count of `(` and the count of `)` as parameters.
