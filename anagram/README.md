# Anagram

**Template:** [Template F: hash map](../TEMPLATES.md#template-f-hash-map) for 49 and 242. **Cards:** [Anagram](../CARDS.md#anagram).

## Tips

**To solve an anagram problem, find the anagram key. Then use the key as the question needs.**

- Two strings are anagrams if they have the same characters, the same number of times, in any order. The key keeps this information and removes the order.
- Anagrams give the same key. Strings that are not anagrams give different keys.
- Key 1, the sorted letters: `"eat"` gives `"aet"`. Key 2, the letter counts: `"eat"` gives `"[1, 0, 0, 0, 1, …]"`. The code for the two keys is in the general solution.

| The question | Use the key like this |
|---|---|
| Are two strings anagrams? (242) | Compare the two keys: `getKeyAnagram(s).equals(getKeyAnagram(t))`. |
| Put the anagrams in groups (49) | Put each word in a `Map` under its key: `map.computeIfAbsent(getKeyAnagram(w), k -> new ArrayList<>()).add(w);` |
| Find the anagrams of a pattern in a text (438, 567) | Compare the key of each window with the key of the pattern (the counts in a sliding window of fixed size). |

## General solution

**Two keys.** Use one of them:

```java
// Key 1: the sorted letters. O(k log k). It works for all char values.
public String getKeyAnagram(String s) {
    char[] chars = s.toCharArray();
    Arrays.sort(chars);
    return new String(chars);            // "eat" → "aet"
}
```

```java
// Key 2: the letter counts as text. O(k). Only for 'a' to 'z'.
public String getKeyAnagram(String s) {
    int[] count = new int[26];
    for (char c : s.toCharArray()) {
        count[c - 'a']++;
    }
    return Arrays.toString(count);       // "eat" → "[1, 0, 0, 0, 1, …]"
}
```

If you are not sure, use key 1. It is short, and it works for all `char` values. Key 2 is faster for long words of `'a'` to `'z'`.

**Use the key:**

```java
// 242: two strings
return getKeyAnagram(s).equals(getKeyAnagram(t));

// 49: many strings
Map<String, List<String>> groups = new HashMap<>();
for (String w : strs) {
    groups.computeIfAbsent(getKeyAnagram(w), k -> new ArrayList<>()).add(w);
}
return new ArrayList<>(groups.values());
```

You do not compare the strings with each other. You compare their keys, or the map finds the key in O(1).

**Rules for the key:**
- The key must be a `String`, not an array. Java compares arrays as objects (like `==`). Two arrays with the same numbers are two different keys.
- Compare two keys with `.equals`, not `==`.
- If you join the counts yourself, put a separator between them. Without it, the counts 1, 11 and the counts 11, 1 both give `"111"`. `Arrays.toString` puts `", "` between them.
- A key from a `char[26]` and `new String(count)` also works, but you cannot read it. The counts are invisible control characters.
- For 242 alone, you can also compare the counts without a `String`: `Arrays.equals(countS, countT)`, or one count with `+1` and `-1`. This is the same idea.

**In Python:** key 1 is `"".join(sorted(s))`. For key 2, use `tuple(count)`. In Python, a `tuple` can be a `dict` key. A `list` cannot.

Other problems with anagrams: 438 Find All Anagrams in a String and 567 Permutation in String (the key of each window, in a sliding window of fixed size), 383 Ransom Note.

---

## 49. Group Anagrams (Medium) — `0049-group-anagrams.java` · `0049-group-anagrams.py`

**Takeaway:** Make a key from each word: the sorted letters. The map puts the words with the same key in one group.

https://leetcode.com/problems/group-anagrams/

**Method (a key from each word):** Sort the letters of each word. All anagrams give the same sorted string. Use this string as the key of a `Map<String, List<String>>`. If the key is new, make a new list with the word. If not, add the word to the list of the key. At the end, return the lists of the map.

There is no anagram check. Equal keys mean anagrams, and different keys mean no anagrams. Thus, the map lookup does the check.

**Visualization:** `strs = ["eat", "tea", "tan", "ate", "nat", "bat"]`.

```text
word   key (sorted)   map after this word
eat    aet            aet: [eat]
tea    aet            aet: [eat, tea]
tan    ant            aet: [eat, tea]        ant: [tan]
ate    aet            aet: [eat, tea, ate]   ant: [tan]
nat    ant            aet: [eat, tea, ate]   ant: [tan, nat]
bat    abt            aet: [eat, tea, ate]   ant: [tan, nat]   abt: [bat]
result: [[eat, tea, ate], [tan, nat], [bat]] (LeetCode accepts any order)
```

**Complexity:** O(n × k log k) time for n words of length k. The map holds all words: O(n × k) space.

**Errors that I made:**
- **Time Limit Exceeded.** My first version used the first word of each group as the key. For each new word, it compared the word with each key (`isAnagram` in a loop over all keys). For 10,000 words, that is approximately 50 million comparisons, and each comparison made a new `HashMap`. A map finds a key in O(1) only if you know the key. Make the key from the word alone.
- `new ArrayList<>({inputS})` is not Java. `{...}` works only when you declare an array. Use `new ArrayList<>(List.of(inputS))`. `List.of` alone gives a list that you cannot change.
- `anagramMap.put(key, val.add(inputS))`: `add` returns a `boolean`, not the list. Also, the list in the map is the same object as `val`. Thus, `val.add(inputS);` is sufficient. (A `;` was also missing.)
- `chars.toString()` on an array gives the object id (for example `[C@1b6d3586`), not the letters. Use `new String(chars)` or `String.valueOf(chars)`.
- For the counting key, `new char[(int) 'a']` made 97 slots, not 26. The code of `'a'` is 97.

**Improvements:**
- `anagramMap.computeIfAbsent(anagramKey, k -> new ArrayList<>()).add(inputS);` replaces the `if` / `else`. It makes the list if it is not there, and then it adds the word.

**Next step:** Use the counting key: an `int[26]` and `Arrays.toString(count)`, as in 242. Then each word costs O(k), not O(k log k).

## 242. Valid Anagram (Easy) — `0242-valid-anagram.java` · `0242-valid-anagram.py`

**Takeaway:** Two strings are anagrams if their anagram keys are equal.

https://leetcode.com/problems/valid-anagram/

**Method (compare the keys):** Make a key for each string. Count the letters in an `int[26]`, and change the counts to text with `Arrays.toString`. Two strings are anagrams if their keys are equal. Compare the keys with `.equals`, not `==`: the keys are two different `String` objects.

This method does not need a length check. Strings with different lengths have different counts.

**Visualization:** `s = "anagram"`, `t = "nagaram"`, then `s = "rat"`, `t = "car"`. The index of a letter is `c - 'a'`.

```text
"anagram"  a(0)=3  g(6)=1  m(12)=1  n(13)=1  r(17)=1
           key "[3, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]"
"nagaram"  the same counts, the same key: true

"rat"      a(0)=1  r(17)=1  t(19)=1
"car"      a(0)=1  c(2)=1   r(17)=1
           the keys are different at index 2 and 19: false
```

**Complexity:** O(n + m) time. Each key has 26 counts: O(1) extra space.

**My versions:**
1. Two `int[26]` arrays, one for each string. Then compare the arrays. `Arrays.equals(countS, countT)` compares them in one line.
2. Two `HashMap`s (for the Unicode follow-up), with a length check at the start. The comparison examined only the keys of the first map. This is correct only because of the length check. Without it, `s = "a"` and `t = "ab"` gives `true`.
3. One map with `+1` and `-1`. It is correct also without the length check. This version works for all characters (the Unicode follow-up):

```java
class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> mapString = new HashMap<>();

        // +1 for each character of s, -1 for each character of t: an anagram cancels to 0
        editMap(s, mapString, 1);
        editMap(t, mapString, -1);

        return isCancel(mapString);
    }

    public void editMap(String inputS, HashMap<Character, Integer> alphaNum, int val) {
        for (char c : inputS.toCharArray()) {
            if (alphaNum.get(c) == null) {
                alphaNum.put(c, val);
            } else {
                alphaNum.put(c, alphaNum.get(c) + val);
            }

        }
        return;
    }

    public boolean isCancel(HashMap<Character, Integer> mapString) {

        for (Integer val : mapString.values()) {
            if (val.intValue() != 0) {
                return false;
            }
        }

        return true;
    }
}
```

4. A key for each string (this file), from 49 Group Anagrams. First I used a `char[26]` key with `new String(chars)`. It worked, but I could not see it (see "Errors that I made"). Thus, I changed to an `int[26]` and `Arrays.toString`.

**Errors that I made:**
- On a `char[]`, `chars[i] + 1` is an `int`. Thus, `chars[i] = chars[i] + 1` gives "possible lossy conversion from int to char". Use `chars[i]++`, `chars[i] += 1`, or `(char) (chars[i] + 1)`.
- A `char` count is stored as a character code (1 is `\u0001`, not `'1'`). When I printed the `char` key, I saw nothing. Codes 0 to 31 are invisible control characters.
- `Arrays.toString` on a `char[]` shows characters, not numbers. I saw `[, , , , ...]`. The type of the elements decides what you see. Use an `int[]` to see numbers.
- A `char` can count only to 65,535. Here, a string has a maximum of 50,000 characters, so a `char` count fits. An `int[]` does not have this limit.

**Traps:**
- Compare `Integer` counts with `.equals`, or unbox them to `int`. `==` compares objects, and it fails for counts larger than 127.
- `c - 'a'` is correct only for `'a'` to `'z'`. For other characters, the index is outside `int[26]`, and Java throws `ArrayIndexOutOfBoundsException`. Use a map (version 3).
- A Java `char` is one UTF-16 unit. Some characters (for example, emoji) use two `char`s. To count them exactly, count code points: `s.codePoints()` with a `Map<Integer, Integer>`.

**Improvements:**
- `(int) (chars[c - 'a'] + 1)`: the cast is not necessary. `chars[c - 'a']++` is sufficient.
- Name the array `count`, not `chars`. It holds counts.
- 242 does not need a `String` key. Compare the two arrays with `Arrays.equals(countS, countT)`. A `String` key is necessary only for a map (49).

**Next step:** Write the one-array version: an `int[26]` with `+1` for `s` and `-1` for `t`. Then examine if all counts are 0.
