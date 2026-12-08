# Palindrome

## General solution

Compare the two ends and move inward. Without converting to a `String`, read digits with math:

- last digit: `x % 10`
- remove the last digit: `x / 10`
- first digit: `x / power`, where `power` is the biggest power of 10 that fits (`12321` → `10000`)
- remove the first digit: `x % power`

Digits are just `int`s, so you compare them with `==`.

---

## 9. Palindrome Number (Easy) — `0009-palindrome-number.java`

https://leetcode.com/problems/palindrome-number/

**Idea:** find `power` once. Each step: compare first and last digit, remove both (`x = (x % power) / 10`), and shrink `power` by two digits (`/ 100`). Negative numbers are never palindromes.

**Complexity:** O(number of digits) time, O(1) space.

**Traps I hit:**
- `x % 11 == 0` only works for 2-digit numbers: `131` is a palindrome but not divisible by 11, and `132` is divisible by 11 but not a palindrome.
- **Compute the power once.** If you recompute it from the shrinking `x`, middle zeros disappear: `10021` → `2` looks like a palindrome.
- Stopping when `x < 10` has the same problem. Stop when `power` runs out.
- Two digits are removed each step, so `power / 100`, not `/ 10`.
- `>` vs `>=` in the power loop: `101 / 10 = 10`, and `10 > 10` is false, so the loop stopped one step early.
- `result` started as `false` and was never set to `true`.
- Use `power <= x / 10` (not `power * 10 <= x`) if you grow power that way: `power * 10` can overflow.

**Other approach (more common in interviews):** reverse only **half** the number. Build `rev` from the last digits until `rev >= x`, then check `x == rev` (even length) or `x == rev / 10` (odd length, the middle digit does not matter). Return `false` early for numbers ending in `0`, except `0` itself.
