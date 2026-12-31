# Cards

One small card for each problem: a picture, the key line, one trap and one test. A card takes 10 seconds to read. Read the cards of a family before a new problem of that family, or read all of them before a practice day.

The families are in the same order as in the [README](README.md#families). For the full notes of a problem, open its family folder.

## Sums

```text
1 Two Sum (Easy)

[3, 2, 4], target 6         check each pair i < j
(3,2) = 5   (3,4) = 7   (2,4) = 6 ok  ->  [1, 2]

Do:   your way: all pairs. Next: a map value -> index, look for target - nums[i]. O(n).
Trap: the answer is indices, so don't sort.
Test: [3, 3], 6 -> [0, 1]
```

```text
15 3Sum (Medium)

sorted [-4, -1, -1, 0, 1, 2]       hold nums[i], two pointers on the rest
i = -1:  L = -1, R = 2  -> 0 ok  [-1, -1, 2]
         L = 0,  R = 1  -> 0 ok  [-1, 0, 1]

Do:   sum > 0: R--. sum < 0: L++. sum == 0: add, L++, R--, skip equal nums[L].
Trap: skip equal nums[i] (i > 0), or you get the same triplet two times.
Test: [0, 1, 1] -> []
```

```text
16 3Sum Closest (Medium)

sorted [-4, -1, 1, 2], target 1
i = -4:  -4 - 1 + 2 = -3 (distance 4) -> L++ -> -4 + 1 + 2 = -1 (distance 2)
i = -1:  -1 + 1 + 2 = 2 (distance 1)  <- the closest

Do:   the loops of 15. Keep the sum with the smallest |target - sum|. Equal: return it.
Trap: start closest = nums[0] + nums[1] + nums[2], not 0.
Test: [0, 0, 0], 1 -> 0
```

```text
18 4Sum (Medium)

hold nums[i] and nums[j], two pointers on the rest
sum = (long) a + b + c + d

Do:   15 with 2 outer loops. Skip equal nums[i] (i > 0) and nums[j] (j > i + 1).
Trap: 4 numbers of 10^9 overflow an int: add them as long.
Test: [2, 2, 2, 2, 2], 8 -> [[2, 2, 2, 2]]
```

## Two pointers

```text
4 Median of Two Sorted Arrays (Hard)

[1, 3] + [2, 4]  ->  walk 1, 2, 3 (to the middle)
prev = 2, curr = 3, the total is even  ->  (2 + 3) / 2.0 = 2.5

Do:   walk total / 2 + 1 steps. Each step takes the smaller front value.
Trap: int / 2 removes the .5: divide by 2.0. One array can end first.
Test: [1, 3] + [2] -> 2.0
```

```text
11 Container With Most Water (Medium)

|           |      water = min(h[L], h[R]) x (R - L)
|   |       |      move the SHORTER line: the taller one cannot do better
L --------- R

Do:   start at the two ends, keep the best, move the shorter line.
Trap: don't sort: the width comes from the positions.
Test: [1, 8, 6, 2, 5, 4, 8, 3, 7] -> 49
```

```text
26 Remove Duplicates from Sorted Array (Easy)

[1, 1, 2, 3, 3]      i = the last value kept, j reads each value
 i  j                nums[j] != nums[i]  ->  i++, nums[i] = nums[j]
-> [1, 2, 3, _, _], return i + 1 = 3

Trap: move, then write. The count is i + 1, not i.
Test: [0, 0, 1, 1, 1, 2, 2, 3, 3, 4] -> 5
```

```text
27 Remove Element (Easy)

[3, 2, 2, 3], val 3      i = the next slot to fill
-> [2, 2, _, _], return 2

Do:   put each value that is not val into slot i, then i++.
Trap: the kept values can be in any order.
Test: [0, 1, 2, 2, 3, 0, 4, 2], 2 -> 5
```

## Sliding window

```text
3 Longest Substring Without Repeating Characters (Medium)

"abcabcbb"
[abc]abcbb   -> the next a is in the window: shrink from the left
a[bca]bcbb   -> size 3

Do:   right adds a character. If it is in the set, left removes one.
Trap: grow or shrink in one step, not both. "" -> 0.
Test: "pwwkew" -> 3 ("wke")
```

```text
28 Find the Index of the First Occurrence in a String (Easy)

"sadbutsad", "sad"
[sad]butsad   -> a match at 0

Do:   try each start i where i + m <= n. Stop at the first difference.
Trap: declare j before the inner loop: j == m after the loop means a match.
Test: "leetcode", "leeto" -> -1
```

## Binary search

```text
35 Search Insert Position (Easy)

[1, 3, 5, 6], target 2
the middle value is 3  ->  2 < 3  ->  keep the left half [1]
[1]  ->  2 > 1  ->  insert after it  ->  index 1

Do:   your way: recursive calls on half slices. Add middle for the right half.
Next: low / high indices, no copies. low is the insert position.
Test: [1, 3, 5, 6], 7 -> 4
```

## Linked list

```text
2 Add Two Numbers (Medium)

  2 -> 4 -> 3      (342)
+ 5 -> 6 -> 4      (465)
= 7 -> 0 -> 8      (807)      4 + 6 = 10: write 0, carry 1

Do:   digit = sum % 10, carry = sum / 10.
Trap: loop while l1 or l2 or the carry is left: [5] + [5] = [0, 1].
Test: [9, 9] + [1] -> [0, 0, 1]
```

```text
19 Remove Nth Node From End of List (Medium)

dummy -> 1 -> 2 -> 3 -> 4 -> 5 -> null, n = 2
keep slow and fast n + 1 = 3 nodes apart
fast reaches null  ->  slow is at 3  ->  slow.next = slow.next.next  ->  1 2 3 5

Trap: without a dummy node, removing the head is a special case: [1], 1 -> [].
Test: [1, 2], 1 -> [1]
```

```text
21 Merge Two Sorted Lists (Easy)

1 -> 2 -> 4
1 -> 3 -> 4        take the smaller head, connect it, move its list
-> 1 -> 1 -> 2 -> 3 -> 4 -> 4

Trap: exactly one list moves in each step. One list can be empty.
Test: [] + [0] -> [0]
```

```text
206 Reverse Linked List (Easy)

null <- 1    2 -> 3 -> null
       prev  curr
next = curr.next;  curr.next = prev;  prev = curr;  curr = next;

Do:   bookmark, turn, move prev, move curr. Return prev.
Trap: save curr.next before you turn it.
Test: [1, 2] -> [2, 1]
```

## Stack

```text
20 Valid Parentheses (Easy)

"( [ ] )"
push (   push [   ] matches [: pop   ) matches (: pop   -> empty -> true

Trap: a closer with an empty stack -> false. An odd length -> false.
Test: "(]" -> false
```

```text
155 Min Stack (Medium)

push 5 -> [5, min 5]
push 3 -> [3, min 3]
push 7 -> [7, min 3]
pop    -> the top row is [3, min 3] -> getMin = 3

Do:   each row keeps [value, the minimum at its level].
Trap: one minVal variable cannot find the old minimum after a pop.
Test: push -2, 0, -3; getMin -> -3; pop; top -> 0; getMin -> -2
```

```text
402 Remove K Digits (Medium)

"1432219", k = 3
3 pops 4, 2 pops 3, 1 pops 2 (k is used up)  ->  stack 1 2 1 9  ->  "1219"

Do:   a smaller digit pops the bigger digits before it while k > 0.
      After the loop, pop the k that is left.
Trap: zeros at the start: "10200", 1 -> "200". An empty answer -> "0".
Test: "10", 2 -> "0"
```

```text
496 Next Greater Element I (Easy)

nums2 = [1, 3, 4, 2]
3 pops 1 -> 1:3     4 pops 3 -> 3:4     4 and 2 stay -> -1
nums1 = [4, 1, 2] -> [-1, 3, -1]

Do:   run the 739 stack on nums2. Store value -> next greater in a map.
Trap: "the first greater to the right", not "the biggest to the right".
Test: [2, 4], [1, 2, 3, 4] -> [3, -1]
```

```text
503 Next Greater Element II (Medium)

[1, 2, 1]  read as  1 2 1 | 1 2 1       (i % n)
round 1: 2 pops index 0 -> ans[0] = 2
round 2: 2 (i = 4) pops index 2 -> ans[2] = 2;  index 1 stays -> -1
-> [2, -1, 2]

Do:   loop 2n, read nums[i % n], push only when i < n. Fill -1 first.
Trap: an equal value is not greater: use <.
Test: [1, 2, 3, 4, 3] -> [2, 3, 4, -1, 4]
```

```text
739 Daily Temperatures (Medium)

[73, 74, 75, 71, 69, 72, 76, 73]
72 pops 69 (1 day) and 71 (2 days); 76 pops 72, 75, ...
-> [1, 1, 4, 2, 1, 1, 0, 0]

Do:   push indices. A warmer day pops each colder day d: ans[d] = i - d.
Trap: warmer means strictly higher: <, not <=.
Test: [30, 60, 90] -> [1, 1, 0]
```

```text
853 Car Fleet (Medium)

target 12, cars (position: time)   10:1   8:1   5:7   3:3   0:12
from the front:  1 new | 1 joins | 7 new | 3 joins | 12 new  ->  3 fleets

Do:   time = (double) (target - position) / speed. Sort by position.
      A time larger than the last fleet's time starts a new fleet.
Trap: an equal time joins (they meet at the target). Cast to double before /.
Test: 10, [3], [3] -> 1
```

```text
901 Online Stock Span (Medium)

prices 100  80  60  70  60  75  85
75 pops 60 (span 1) and 70 (span 2)  ->  1 + 1 + 2 = 4

Do:   a stack of [price, span]. Pop while the top price <= today, add its span.
Trap: an equal price continues the span: <=. Today counts: start at 1.
Test: 100 80 60 70 60 75 85 -> 1 1 1 2 1 4 6
```

## Backtracking

```text
17 Letter Combinations of a Phone Number (Medium)

"23":  [""]  ->  [a, b, c]  ->  [ad, ae, af, bd, be, bf, cd, ce, cf]
                 round 1        round 2
                 (digit 2)      (digit 3)

Outer: digits.length() rounds = the length of one finished result.
       Each round makes each result one letter longer.
Inner: each result x each letter of this digit.
Trap:  "" -> [], not [""].
Test:  "2" -> [a, b, c]
```

```text
22 Generate Parentheses (Medium)

n = 2:  ""  ->  (  ->  ((, ()  ->  ((), ()(  ->  (()), ()()
                r1     r2          r3            r4

Outer: 2n rounds = the length of one finished result (n "(" and n ")").
       Each round makes each result one character longer.
Inner: each result x each of "(" and ")".
Keep:  a string only if 0 <= balance <= the characters left.
Trap:  ")" first gives the balance -1: drop it.
Test:  n = 3 -> 5 strings
```

## Math and simulation

```text
6 Zigzag Conversion (Medium)

P   A   H   N        rows repeat every cycle = 2 x numRows - 2 characters
A P L S I I G        step = i % cycle
Y   I   R            row = step < numRows ? step : cycle - step   (down, then up)

Build: for each row r, copy each character whose row is r.
Trap:  numRows == 1 -> cycle = 0 -> i % 0 crashes.
Test:  "PAYPALISHIRING", 3 -> "PAHNAPLSIIGYIR"
```

```text
7 Reverse Integer (Medium)

-123        ->  digits 3, 2, 1 (with % 10 and / 10)  ->  -321
1534236469  ->  9646324351 > 2147483647              ->  0

Do:   make the reversed number as a long, then check the int range.
Trap: outside -2^31 .. 2^31 - 1 -> return 0.
Test: 120 -> 21
```

```text
8 String to Integer (atoi) (Medium)

"   -42abc"  ->  strip  ->  sign -  ->  4  ->  42  ->  'a' stops  ->  -42

Do:   result = result * 10 + (c - '0'). Clamp after each digit.
Trap: a sign only at index 0: "+-12" -> 0. "words 987" -> 0.
Test: "-91283472332" -> -2147483648
```

```text
12 Integer to Roman (Medium)

1994  =  1   |  9   |  9   |  4
         M   |  CM  |  XC  |  IV     ->  MCMXCIV
(one, five, ten) for each place: (I, V, X) (X, L, C) (C, D, M)

Trap: 4 -> one + five, 9 -> one + ten.
Test: 58 -> LVIII
```

```text
13 Roman to Integer (Easy)

M C M X C I V
+1000  -100  +1000  -10  +100  -1  +5  =  1994

Do:   add each symbol. Subtract it if it is smaller than the next symbol.
Trap: the last symbol is always added.
Test: "LVIII" -> 58
```

## Arrays and strings

```text
14 Longest Common Prefix (Easy)

["flower", "flow", "flight"]
"flower"  ->  "flow" (for flow)  ->  "fl" (for flight)

Do:   start with the first string. Cut its end until each string starts with it.
Trap: no common letter -> "".
Test: ["dog", "racecar", "car"] -> ""
```

## Palindrome

```text
5 Longest Palindromic Substring (Medium)

"babad"
center a (i = 1):  b a b  ->  "bab"
center between i and i + 1: no equal pair

Do:   expand from (i, i) and from (i, i + 1). Keep the longest.
Trap: an even palindrome needs the second center.
Test: "cbbd" -> "bb"
```

```text
9 Palindrome Number (Easy)

12321, power = 10000
1 vs 1  ->  x = 232, power = 100
2 vs 2  ->  x = 3,   power = 1  ->  3 vs 3  ->  true

Do:   first = x / power, last = x % 10. Then x = (x % power) / 10, power /= 100.
Trap: a negative number -> false. A number that ends with 0 -> false (10).
Test: -121 -> false
```

## Anagram

```text
49 Group Anagrams (Medium)

"eat" -> key "aet"    "tea" -> "aet"    "tan" -> "ant"
map:  aet -> [eat, tea, ate]    ant -> [tan, nat]    abt -> [bat]

Do:   key = the sorted letters. The map puts the words with one key in one group.
Trap: the key must be the same for each anagram. The word itself is not a key.
Test: [""] -> [[""]]
```

```text
242 Valid Anagram (Easy)

"anagram"   a:3 g:1 m:1 n:1 r:1
"nagaram"   a:3 g:1 m:1 n:1 r:1   ->  equal  ->  true

Do:   key = Arrays.toString(the int[26] counts). Compare the keys.
Trap: c - 'a' works only for 'a' to 'z'.
Test: "rat", "car" -> false
```

## Top k

```text
347 Top K Frequent Elements (Medium)

[1, 1, 1, 2, 2, 3], k = 2      counts 1:3  2:2  3:1
buckets [1] = [3]   [2] = [2]   [3] = [1]   ->  read from the top  ->  [1, 2]

Do:   a count is 1 to n, so it is a bucket index. Or: a max-heap by count.
Trap: the comparator reads countMap: finish the counts before the first add.
Test: [1], 1 -> [1]
```

```text
621 Task Scheduler (Medium)

AAABBB, n = 2
A B _ | A B _ | A B  ->  8

Do:   a heap of counts + a waiting queue [count left, ready box = box + n + 1].
      If the heap is empty, jump to the next ready box.
Formula: max(tasks.length, (most - 1) x (n + 1) + ties)
Trap: no idle time after the last task.
Test: AAABBB, 0 -> 6
```

```text
703 Kth Largest Element in a Stream (Easy)

k = 3, [4, 5, 8, 2]  ->  a min-heap of the 3 largest: [4, 5, 8]  ->  top 4
add 3  ->  3 < 4, no change          ->  4
add 5  ->  poll 4, add 5: [5, 5, 8]  ->  5

Do:   a min-heap of size k, as a field. Its top is the k-th largest.
Trap: nums can be empty: the heap can have fewer than k at the start.
Test: add 3, 5, 10, 9, 4 -> 4, 5, 5, 8, 8
```

```text
767 Reorganize String (Medium)

"aab":   i = 0: a (ready again at 2) | i = 1: b | i = 2: a  ->  "aba"
"aaab":  a is ready at 4, nothing is ready at 3          ->  ""

Do:   621 with n = 1. The heap item keeps the letter.
Trap: possible only if the most common letter has <= (length + 1) / 2 copies.
Test: "aaabb" -> "ababa"
```

```text
973 K Closest Points to Origin (Medium)

[[3, 3], [5, -1], [-2, 4]], k = 2
x*x + y*y:  18, 26, 20  ->  the 2 smallest  ->  [3, 3], [-2, 4]

Do:   a heap of points by x*x + y*y. Poll k times. No square root.
Trap: equal distances: keep the points in the heap, not only the distances.
Test: [[1, 3], [-2, 2]], 1 -> [[-2, 2]]
```

```text
1046 Last Stone Weight (Easy)

[2, 7, 4, 1, 8, 1]
8, 7 -> 1    4, 2 -> 2    2, 1 -> 1    1, 1 -> 0    ->  [1]  ->  1

Do:   a max-heap. Poll two, add the difference back if it is > 0.
Trap: no stone left -> 0.
Test: [2, 2] -> 0
```

## Prefix sum

```text
238 Product of Array Except Self (Medium)

nums    [ 1,  2,  3,  4]
before  [ 1,  1,  2,  6]
after   [24, 12,  4,  1]
answer  [24, 12,  8,  6]   = before x after

Trap: start the two products at 1. Use the product, then multiply nums[i] in.
Test: [-1, 1, 0, -3, 3] -> [0, 0, 9, 0, 0]
```

```text
303 Range Sum Query - Immutable (Easy)

nums     [-2,  0,  3, -5,  2, -1]
slot  [0, -2, -2,  1, -4, -2, -3]       slot[i + 1] = slot[i] + nums[i]
sum(0, 2) = slot[3] - slot[0] = 1

Trap: n + 1 slots. The sum includes the two ends.
Test: sum(2, 5) -> -1
```

```text
523 Continuous Subarray Sum (Medium)

[23, 2, 4, 6, 7], k = 6        map: remainder -> the first index, start {0: -1}
i = 0:  23 % 6 = 5    store 5: 0
i = 1:  25 % 6 = 1    store 1: 1
i = 2:  29 % 6 = 5    5 is there, with 0: 2 - 0 = 2  ->  true   (2 + 4 = 6)

Map:  a length is needed -> store a position (the first index), not a count.
Trap: one unit: indices -> {0: -1}. Don't overwrite: the first index is the longest.
Test: [5, 0, 0, 0], 3 -> true      [5], 5 -> false
```

```text
560 Subarray Sum Equals K (Medium)

[1, 1, 1], k = 2               the map starts as {0: 1}
balance 1: look for -1 -> 0    store 1
balance 2: look for  0 -> +1   store 2
balance 3: look for  1 -> +1   ->  count 2

Trap: look first, then store. Add the map value, not 1.
Test: [1, -1, 1], 1 -> 3
```

```text
724 Find Pivot Index (Easy)

nums    [ 1,  7,  3,  6,  5,  6]
before  [ 0,  1,  8, 11, 17, 22]
after   [27, 20, 17, 11,  6,  0]
                     ^ equal at i = 3  ->  3

Do:   your way: after[] from the right, before[] from the left, compare.
Trap: nums[i] is in neither sum. Index 0 can be the pivot: [2, 1, -1] -> 0.
Test: [1, 2, 3] -> -1
```

## Running count

```text
2672 Number of Adjacent Elements With the Same Color (Medium)

n = 4
paint 0 -> 2:  [2, 0, 0, 0]   pairs 0
paint 1 -> 2:  [2, 2, 0, 0]   pairs 1
paint 3 -> 1:  [2, 2, 0, 1]   pairs 1
paint 1 -> 1:  [2, 1, 0, 1]   take away (2, 2)    pairs 0
paint 2 -> 1:  [2, 1, 1, 1]   add 2 new pairs     pairs 2

Trap: 0 is not a color. The same color again changes nothing.
Test: n = 1, paint 0 -> 100000 -> [0]
```
