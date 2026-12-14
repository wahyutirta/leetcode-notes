# Review sheet

The Tips of all families on one page. Read this page before you practice or before an interview. Each section gives the main idea of a family, and what to do for each type of question. For the full method and my notes, open the family.

## Sums (Two Sum, 3Sum, 3Sum Closest, 4Sum)

Problems: 1, 15, 16, 18. Family: [sums](sums/).

**Sort the array. Hold some numbers with loops. Then find the last two numbers with two pointers from the two ends.**

| The question | Do this |
|---|---|
| Find the indices of two numbers with the sum `target` (1) | Do not sort, because a sort moves the indices. Use a `HashMap`. For each number, examine if you already found `target - nums[i]`. |
| Find all sets of 3 numbers with the sum 0 (15) | Sort. Hold 1 number. Use two pointers on the numbers after it. |
| Find the sum of 3 numbers that is nearest to `target` (16) | Use the same loops as 15. Keep the sum with the smallest distance to `target`. |
| Find all sets of 4 numbers with the sum `target` (18) | Sort. Hold 2 numbers. Use two pointers. Calculate the sum as a `long`. |

- If a held number is equal to the number before it, go to the next number. Then the results have no duplicates.

## Two pointers

Problems: 4, 11, 26, 27. Family: [two-pointers](two-pointers/).

**Give each pointer one function. Move each pointer in one direction only. Then each pointer passes each element one time, and the time is O(n).**

| The question | Do this |
|---|---|
| Find a pair, or the widest range (11, and 15, 16, 18 in sums) | Start the pointers at the two ends. Move the pointer that cannot be part of a better result. In 11, move the pointer of the shorter line. |
| Remove values in place (26, 27) | `j` reads all values. `i` is the position for the next value that you keep. "Write, then move" returns `i`. "Move, then write" returns `i + 1`. |
| Use two sorted inputs together (4) | Use one pointer for each input. Take the smaller value, and move only that pointer. |

## Sliding window

Problems: 3, 28. Family: [sliding-window](sliding-window/).

**For a contiguous subarray or substring, `right` adds an element to the window, and `left` removes an element. The two pointers never move back.**

| The question | Do this |
|---|---|
| Find the longest valid window (3) | Add `s[right]`. While the window is not valid, remove `s[left]` and move `left`. |
| Find the shortest valid window | Add `nums[right]`. While the window is valid, record the result, remove `nums[left]` and move `left`. |
| Use a window of fixed size `k` (28) | Add the new element. Then remove the element at `right - k`. |

- For sums with negative numbers, a sliding window does not work. Use prefix sum + hashmap.

## Binary search

Problems: 35. Family: [binary-search](binary-search/).

**On sorted data, look at the middle value. Then remove the half that cannot contain the result.**

- Move the indices `low` and `high`. Do not use slices.
- Calculate `mid = low + (high - low) / 2`. This calculation cannot overflow.
- If the array does not contain the target, `low` is the insert position (35).

## Linked list

Problems: 2, 19, 21, 206. Family: [linked-list](linked-list/).

**Save the next node before you change a link. Put a dummy node in front of the head.**

| The question | Do this |
|---|---|
| Reverse the list (206) | Bookmark `next`. Turn `curr.next = prev`. Move `prev`. Move `curr`. Return `prev`. |
| Remove the n-th node from the end (19) | Start two pointers at a dummy node. Keep a gap of `n + 1` between them. |
| Merge or add two lists (21, 2) | Use one pointer for each list. Continue while one list has nodes. In 2, also continue while the carry is not 0. |
| Find the middle or a cycle | `slow` moves 1 step, and `fast` moves 2 steps. |

## Stack

Problems: 20. Family: [stack](stack/).

**Use a stack when the newest open item must close first.**

- Push each opening bracket.
- For a closing bracket, the top of the stack must be the opening bracket of the same type. If the stack is empty or the top is incorrect, return `false`.
- At the end, the stack must be empty.
- A string with an odd length is never valid (20).

## Backtracking

Problems: 17, 22. Family: [backtracking](backtracking/).

**If you do not know the number of nested loops, make each partial result one step longer in each round. Remove a partial result immediately when it cannot become a correct result.**

| The question | Do this |
|---|---|
| Find all letter combinations (17) | In each round, add each letter of the next digit to each string. |
| Find all valid strings (22) | In each round, add `(` and `)` to each string. Keep a string only if its sum is not less than 0 and not larger than the number of characters that remain. |

- Backtracking is the recursive form of the same method: add a choice, go one level down, then remove the choice.

## Math and simulation

Problems: 6, 7, 8, 12, 13. Family: [math-and-simulation](math-and-simulation/).

**Do the steps of the problem exactly, with integer arithmetic. `% 10` gives the last digit, and `/ 10` removes it.**

| The question | Do this |
|---|---|
| Read or reverse the digits of a number (7, 12) | Use `% 10` and `/ 10`. Do not change the number into a `String`. |
| Keep the result in the `int` range (7, 8) | Examine the value before the multiplication, or calculate in a `long` and compare after each digit. |
| Follow a pattern that repeats (6) | Use `i % cycle` to find the position in the cycle. |
| Convert Roman numerals (12, 13) | Convert one digit at a time with the (one, five, ten) letters. If a symbol is smaller than the next symbol, subtract it. |

- To add with a carry, `sum % 10` is the digit, and `sum / 10` is the carry. Continue while the carry is not 0 (2, in linked-list).
- Test the special cases: `numRows = 1`, negative numbers, and the limits of `int`.

## Arrays and strings

Problems: 14. Family: [arrays-and-strings](arrays-and-strings/).

**Scan the input one time. Keep only the result so far, and make it correct for each next item.**

- Common prefix (14): the first string is the first prefix. For each next string, remove the last character of the prefix until the string starts with the prefix.

## Palindrome

Problems: 5, 9. Family: [palindrome](palindrome/).

**Compare the two sides: from the two ends to the center, or from a center to the two ends.**

| The question | Do this |
|---|---|
| Is it a palindrome? (9) | Compare the first and the last item. Then remove the two items, and continue to the center. |
| Find the longest palindrome in a string (5) | Expand from each center: `(i, i)` for an odd length, and `(i, i + 1)` for an even length. |

## Anagram

Problems: 49, 242. Family: [anagram](anagram/).

**To solve an anagram problem, find the anagram key. Then use the key as the question needs.**

- Two strings are anagrams if they have the same characters, the same number of times, in any order. The key keeps this information and removes the order.
- Anagrams give the same key. Strings that are not anagrams give different keys.
- Key 1, the sorted letters: `"eat"` gives `"aet"`. Key 2, the letter counts: `"eat"` gives `"[1, 0, 0, 0, 1, …]"`. The code for the two keys is in the general solution.

| The question | Use the key like this |
|---|---|
| Are two strings anagrams? (242) | Compare the two keys: `getKeyAnagram(s).equals(getKeyAnagram(t))`. |
| Put the anagrams in groups (49) | Put each word in a `Map` under its key: `map.computeIfAbsent(getKeyAnagram(w), k -> new ArrayList<>()).add(w);` |
| Find the anagrams of a pattern in a text (438, 567) | Compare the key of each window with the key of the pattern (the counts in a sliding window of fixed size). |
