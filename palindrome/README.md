# Palindrome

**Template:** [Template D: two pointers](../TEMPLATES.md#template-d-two-pointers) for 5, and [Template E: math and simulation](../TEMPLATES.md#template-e-math-and-simulation) for 9. **Cards:** [Palindrome](../CARDS.md#palindrome).

## Tips

**Compare the two sides: from the two ends to the center, or from a center to the two ends.**

| The question | Do this |
|---|---|
| Is it a palindrome? (9) | Compare the first and the last item. Then remove the two items, and continue to the center. |
| Find the longest palindrome in a string (5) | Expand from each center: `(i, i)` for an odd length, and `(i, i + 1)` for an even length. |

## General solution

A palindrome reads the same from the left and from the right. All palindrome problems compare the two sides. But the problems in this family use different techniques for the comparison. Thus, this family groups the problems by topic, not by technique.

| Method | How | Problems |
|---|---|---|
| Compare the two ends | Compare the first and the last item. Then move the two ends to the center. | 9, and 125 Valid Palindrome |
| Expand from the center | Start at a center. Move out while the two sides are equal. | 5 |

**Compare the two ends of a number** (9). You can read the digits with arithmetic. You do not have to change the number into a `String`. The digit rules are in [math-and-simulation](../math-and-simulation/).
- First digit: `x / power`. `power` is the largest power of 10 that is not larger than `x` (`12321` → `10000`).
- Last digit: `x % 10`
- Remove the two digits: `x = (x % power) / 10` and `power = power / 100`. Then continue to the center.

**Expand from the center** (5): Use this method to find the longest palindrome in a string. Start at the center, and move out. Each palindrome has a center. For an odd length (`"aba"`), the center is a character. For an even length (`"abba"`), the center is the space between two characters. For each center, expand while the two sides are equal.

```
odd:   a b a          even:  a b b a
         ↑                     ↑ ↑
       (i, i)                (i, i+1)
```

Other problems with palindromes: 125 Valid Palindrome and 680 Valid Palindrome II (compare the two ends), 647 Palindromic Substrings (expand from the center), 234 Palindrome Linked List (find the middle and reverse the second half, as in [linked-list](../linked-list/)), 131 Palindrome Partitioning (backtracking), 409 Longest Palindrome (count the characters), 516 Longest Palindromic Subsequence (dynamic programming).

---

## 5. Longest Palindromic Substring (Medium) — `0005-longest-palindromic-substring.java` · `0005-longest-palindromic-substring.py`

**Takeaway:** Each palindrome has a center. Expand from `(i, i)` and from `(i, i + 1)`.

https://leetcode.com/problems/longest-palindromic-substring/

**Method:** Each palindrome has a center: a character (odd length) or the space between two characters (even length). For each index `i`, expand from `(i, i)` and from `(i, i + 1)` while the two sides are equal. Keep the longest result.

**Visualization:** `s = "babad"`.

```text
i  odd center (i, i)           even center (i, i + 1)   longest
0  b         → "b"             b|a  not equal → ""      "b"
1  a → bab   → "bab"           a|b  not equal → ""      "bab"
2  b → aba   → "aba"           b|a  not equal → ""      "bab"   (same length: no change)
3  a → (b≠d) → "a"             a|d  not equal → ""      "bab"
4  d         → "d"             d|-  end       → ""      "bab"
```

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

**Takeaway:** Compare the first digit (`x / power`) and the last digit (`x % 10`). Calculate `power` one time.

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
