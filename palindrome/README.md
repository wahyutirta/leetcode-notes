# Palindrome

## General solution

Compare the two ends, and then move to the center. You can read digits with arithmetic. You do not have to change the number into a `String`:

- Last digit: `x % 10`
- Remove the last digit: `x / 10`
- First digit: `x / power`. `power` is the largest power of 10 that is not larger than `x` (`12321` → `10000`).
- Remove the first digit: `x % power`

Digits are `int` values. Compare them with `==`.

**To find the longest palindrome in a string**, use the opposite direction: start at the center and move out. Each palindrome has a center. For an odd length (`"aba"`), the center is a character. For an even length (`"abba"`), the center is the space between two characters. For each center, expand while the two sides are equal.

```
odd:   a b a          even:  a b b a
         ↑                     ↑ ↑
       (i, i)                (i, i+1)
```

---

## 5. Longest Palindromic Substring (Medium) — `0005-longest-palindromic-substring.java` · `0005-longest-palindromic-substring.py`

https://leetcode.com/problems/longest-palindromic-substring/

**Method:** For each index `i`, expand from `(i, i)` and from `(i, i + 1)`. Keep the longest result.

**Complexity:** O(n²) expansions. Each expansion step also calls `substring`, and `substring` copies characters. This copy makes the worst case (`"aaaa…a"`) almost O(n³).

**Errors that I made:**
- **The order in `&&`:** `s.charAt(right)` ran **before** the check `right < s.length()`. The result was a crash at the last even center. Put the bounds checks first. `&&` stops at the first `false`.
- **`substring(begin, end)` does not include `end`.** The palindrome is from `left` to `right`. Use `substring(left, right + 1)`. `right - 1` makes it shorter. Because `end` is not included, `end - begin` is the length.
- `longest = (odd or even)` replaced the best result in each loop. Also compare with `longest`.
- I returned `s`, not `longest`.

**Improvement:** In the loop, record only the indices. Call `substring` **one time** at the end:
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
This is O(n²) time and O(1) extra space. Manacher's algorithm is O(n), but interviews almost never ask for it.

## 9. Palindrome Number (Easy) — `0009-palindrome-number.java` · `0009-palindrome-number.py`

https://leetcode.com/problems/palindrome-number/

**Method:** Find `power` one time. In each step, compare the first and the last digit. Remove the two digits: `x = (x % power) / 10`. Then make `power` two digits shorter: `/ 100`. A negative number is never a palindrome.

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
