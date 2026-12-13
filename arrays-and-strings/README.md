# Arrays and strings

## General solution

These problems need no special technique. Scan the input directly, and keep only the answer so far. Then make the answer correct for each next item.

**Common prefix of many strings** (14). Three methods:
- **Horizontal:** The first string is the first prefix. For each next string, remove the last character of the prefix until the string starts with the prefix.
- **Vertical:** Compare all strings at index 0, then at index 1, and continue. Stop at the first index where a character is different, or where a string ends.
- **Sort:** Sort the strings. Then compare only the first and the last string. They are the two most different strings.

`s.startsWith("")` is always `true`. Thus, the empty string is a common prefix of all strings, and the horizontal method always stops.

**Count characters** (242). To find if two strings have the same characters, count the characters. For `'a'` to `'z'`, use an `int[26]` with the index `c - 'a'`. For other characters, use a `Map`. You need only one count: add 1 for the first string, subtract 1 for the second string, and then examine if all counts are 0.

Other problems in this family: 58 Length of Last Word, 151 Reverse Words in a String, 217 Contains Duplicate, 49 Group Anagrams.

---

## 14. Longest Common Prefix (Easy) — `0014-longest-common-prefix.java` · `0014-longest-common-prefix.py`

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

## 242. Valid Anagram (Easy) — `0242-valid-anagram.java` · `0242-valid-anagram.py`

https://leetcode.com/problems/valid-anagram/

**Method (the counts cancel):** Use one map. For each character of `s`, add 1 to its count. For each character of `t`, subtract 1. If all counts are 0 at the end, the two strings have the same characters. Then `t` is an anagram of `s`.

**Visualization:** `s = "rat"`, then `t = "tar"` and `t = "car"`.

```text
after s = "rat":   r: 1   a: 1   t: 1
after t = "tar":   r: 0   a: 0   t: 0            all counts are 0: true

after s = "rat":   r: 1   a: 1   t: 1
after t = "car":   r: 0   a: 0   t: 1   c: -1    not all counts are 0: false
```

This method does not need a length check. An extra character in `t` gives a negative count. A missing character gives a positive count.

**Complexity:** O(n + m) time. The map has one entry for each different character: O(k) space. For `'a'` to `'z'` only, k is not more than 26.

**My versions:**
1. Two `int[26]` arrays, one for each string. Then compare the arrays. This is correct, and it is the fastest version for lowercase letters.
2. Two `HashMap`s (for the Unicode follow-up), with a length check at the start. The comparison examined only the keys of the first map. This is correct only because of the length check. Without it, `s = "a"` and `t = "ab"` gives `true`.
3. One map with `+1` and `-1` (this file). It is correct also without the length check.

**Traps:**
- Compare `Integer` counts with `.equals`, or unbox them to `int`. `==` compares objects, and it fails for counts larger than 127.
- `c - 'a'` is correct only for `'a'` to `'z'`. For other characters, the index is outside `int[26]`, and Java throws `ArrayIndexOutOfBoundsException`. Use a map.
- A Java `char` is one UTF-16 unit. Some characters (for example, emoji) use two `char`s. To count them exactly, count code points: `s.codePoints()` with a `Map<Integer, Integer>`.

**Improvements:**
- `alphaNum.put(c, alphaNum.getOrDefault(c, 0) + val);` replaces the `if` / `else`. `alphaNum.merge(c, val, Integer::sum);` also works.
- A length check at the start is a fast exit: `if (s.length() != t.length()) return false;`.
- Remove `return;` at the end of a `void` method.
- Declare the types as `Map<Character, Integer>`.
- For `'a'` to `'z'` only, one `int[26]` array with `+1` and `-1` is faster: no hashing and no boxing. In that version, `(int) c - (int) 'a'` can be `c - 'a'`.

**Next step:** Write the one-array version (`int[26]`, `+1` and `-1`). Then try 49 Group Anagrams.
