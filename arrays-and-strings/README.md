# Arrays and strings

**Template:** [Template L: keep the answer so far](../TEMPLATES.md#template-l-keep-the-answer-so-far) for 14. **Cards:** [Arrays and strings](../CARDS.md#arrays-and-strings).

## Tips

**Scan the input one time. Keep only the result so far, and make it correct for each next item.**

- Common prefix (14): the first string is the first prefix. For each next string, remove the last character of the prefix until the string starts with the prefix.

## General solution

These problems need no special technique. Scan the input directly, and keep only the answer so far. Then make the answer correct for each next item.

**Common prefix of many strings** (14). Three methods:
- **Horizontal:** The first string is the first prefix. For each next string, remove the last character of the prefix until the string starts with the prefix.
- **Vertical:** Compare all strings at index 0, then at index 1, and continue. Stop at the first index where a character is different, or where a string ends.
- **Sort:** Sort the strings. Then compare only the first and the last string. They are the two most different strings.

`s.startsWith("")` is always `true`. Thus, the empty string is a common prefix of all strings, and the horizontal method always stops.

Other problems in this family: 58 Length of Last Word, 151 Reverse Words in a String, 217 Contains Duplicate. The anagram problems (242, 49) are in [anagram](../anagram/).

---

## 14. Longest Common Prefix (Easy) — `0014-longest-common-prefix.java` · `0014-longest-common-prefix.py`

**Takeaway:** The first string is the first prefix. Make the prefix shorter until each string starts with it.

https://leetcode.com/problems/longest-common-prefix/

**Method (horizontal):** The first word is the first prefix. For each next word, ask: "Does **the word** start with **my prefix**?" If not, remove the last character of the prefix, and ask again. The prefix keeps its shorter value for the next words.

**Visualization:** `strs = ["flower", "flow", "flight"]`.

```text
i  word      prefix    word.startsWith(prefix)?  action
0  flower    -         -                         prefix = "flower"
1  flow      "flower"  no                        remove the last character
1  flow      "flowe"   no                        remove the last character
1  flow      "flow"    yes                       next word
2  flight    "flow"    no                        remove the last character
2  flight    "flo"     no                        remove the last character
2  flight    "fl"      yes                       next word
Result: "fl"
```

For `["dog", "racecar", "car"]`, the prefix becomes `""`. Each word starts with `""`. Thus, the loop stops, and the result is `""`.

**Complexity:** O(n × m) time, where n is the number of strings and m is the length of the first string. Each `substring` makes a new string.

**Errors that I made:**
- **The loop did not stop for `i = 0`.** `while (true)` had no `break` in the `i == 0` branch. The result was an infinite loop.
- For `i ≥ 1`, `tmpPrefix` was `""` at the start of the loop. No line put a real value in it.
- **The question was in the wrong direction.** Ask: "Does **the current word** start with **my prefix**?" Write `currentString.startsWith(lPrefix)`.
- **I made the wrong string shorter.** If the word does not start with the prefix, make the **prefix** shorter, not the word.
- `lPrefix` did not change after `i = 0`. The prefix must keep the new, shorter value for the next words.
- `boolean isMatch = false;` and then `while (isMatch)`: the loop never ran. A `while` loop runs only while its condition is true. Use `while (!isMatch)`.

**Improvements:**
- `while (!isMatch)` is shorter than `while (isMatch != true)`.
- Set `lPrefix = strs[0]` before the loop, and start the loop at `i = 1`. Then the `i == 0` branch is not necessary.
- The flag is not necessary: `while (!strs[i].startsWith(lPrefix)) { lPrefix = lPrefix.substring(0, lPrefix.length() - 1); }`
- If `lPrefix` becomes `""`, return `""` immediately. The remaining words cannot change it.

**Next step:** Write the vertical version: compare one column at a time, and stop at the first difference.
