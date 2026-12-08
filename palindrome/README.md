# Palindrome

## General solution

Compare the two ends and move inward. Without converting to a `String`, read digits with math:

- last digit: `x % 10`
- remove the last digit: `x / 10`
- first digit: `x / power`, where `power` is the biggest power of 10 that fits (`12321` → `10000`)
- remove the first digit: `x % power`

Digits are just `int`s, so you compare them with `==`.

**Finding the longest palindrome inside a string** works the other way around: grow **from the middle outward**. Every palindrome has a center: a character for odd lengths (`"aba"`), or the gap between two characters for even lengths (`"abba"`). For each center, expand while both sides match.

```
odd:   a b a          even:  a b b a
         ↑                     ↑ ↑
       (i, i)                (i, i+1)
```

---

## 5. Longest Palindromic Substring (Medium) — `0005-longest-palindromic-substring.java`

https://leetcode.com/problems/longest-palindromic-substring/

**Idea:** for every index `i`, expand from `(i, i)` and from `(i, i + 1)`, and keep the longest result overall.

**Complexity:** O(n²) expansions. Calling `substring` on every expansion step adds copying (worst case `"aaaa…a"`), so it's closer to O(n³) there.

**Traps I hit:**
- **`&&` order:** `s.charAt(right)` ran **before** `right < s.length()` was checked → crash on the last even center. Bounds checks go first: `&&` stops at the first `false`.
- **`substring(begin, end)` excludes `end`.** The palindrome covers `left..right`, so it's `substring(left, right + 1)`. (`right - 1` makes it even shorter.) An exclusive end means `end - begin` is the length.
- `longest = (odd or even)` replaced the best result on every loop. Compare with `longest` too.
- Returned `s` instead of `longest`.

**Possible improvement:** inside the loop, track only the indices, and call `substring` **once** at the end:
```java
private int expand(String s, int left, int right) {
    while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
        left--;
        right++;
    }
    return right - left - 1;   // the loop stops one step past each side
}
// in the main loop: len = max(odd, even); start = i - (len - 1) / 2; end = i + len / 2;
```
O(n²) time, O(1) extra space. (Manacher's algorithm does O(n), but it's rarely expected.)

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
