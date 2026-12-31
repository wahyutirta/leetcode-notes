# Prefix sum

**Template:** [Template C: prefix sum](../TEMPLATES.md#template-c-prefix-sum) for 238, 303, 523, 560 and 724. **Cards:** [Prefix sum](../CARDS.md#prefix-sum).

## Tips

**For the sum of a subarray, store each balance (prefix sum). At each index, look for `key - k`.**

- The balance is the sum from index 0 to this index. The sum of a subarray is the difference of two balances: the later balance − the earlier balance.
- You want the difference `k`. Thus, at each index, look for the earlier balance `key - k`. Each earlier balance with this value starts one subarray.
- This method works with negative numbers. A sliding window does not.
- Start with the balance before index 0, the value 0: `mapSum.put(0, 1)` in 560, and slot 0 in 303. Then a range that starts at index 0 needs no special case.
- The map value is how many times the balance appeared before this index. Add the value, not 1. A value is more than 1 only when the balance comes back: with a 0 or a negative number. Test with `[1, -1, 1]`, k = 1 (560).

**Which sum to store.** First write what the sum means, in one sentence. Then the start value and the step follow:

| The sum means | Start | Step |
|---|---|---|
| the sum up to i, with `nums[i]` (560) | `up[0] = nums[0]` | `up[i] = up[i - 1] + nums[i]` |
| the sum before i, without `nums[i]` (724) | `before[0] = 0` | `before[i] = before[i - 1] + nums[i - 1]` |
| the sum after i, without `nums[i]` (724) | `after[n - 1] = 0` | `after[i] = after[i + 1] + nums[i + 1]` |
| an extra 0 slot: `slot[i + 1]` is the sum up to i (303) | `slot[0] = 0` | `slot[i + 1] = slot[i] + nums[i]` |

- Look at what the sum at `i` means, not at the start value. If it does not include `nums[i]` (724, 238), the step uses the neighbor: `nums[i - 1]` for before, `nums[i + 1]` for after. If the step makes a sum that includes `nums[i]` (303, 560), it adds `nums[i]`.
- A fast check: write index 1 by hand. `before[1]` must be `nums[0]`, and `up[1]` must be `nums[0] + nums[1]`.
- For products, the same table works, but the start is 1, not 0: 1 is "nothing" for a product (238).

**The "nothing" value at the start.** Try a range or a subarray that starts at index 0.

- If the formula then needs index −1 (`prefix[left - 1]`), or a subarray from index 0 is lost, put the "nothing" value at the start: 0 for a sum, 1 for a product, and `{0: 1}` in a map of balances, or `{0: -1}` in a map of first indices (523).
- Does the array need an extra place? Ask: "What is the largest index that my formula reads?" If it reads the sum of all n numbers (303: `slot[right + 1]` with `right = n - 1`), the array needs n + 1 places. If it reads only "before i" for each index (724, 238), n places are sufficient: the "nothing" value goes at index 0.

**What the map value means.** Before you write the map, decide what it stores for each balance or remainder: how many times (an occurrence), or where (a position).

| The question asks | The map value | Start | When the key comes back |
|---|---|---|---|
| how many subarrays (560, 974) | how many times it appeared | `{0: 1}` | Add the value to the count. Then add 1 to the value. |
| a subarray with a length (523) | the first index where it appeared | `{0: -1}` | Check the length `i - first index`. Do not overwrite the first index. |

- Use one unit in the map. If the loop stores the index `i`, the start is −1. If it stores the count of items `i + 1`, the start is 0 (523).

| The question | Do this |
|---|---|
| The number of subarrays with the sum k (560) | A map: balance → how many times. At each index, add the value of `key - k` to the count. Then store `key`. |
| A subarray with 2 or more numbers and a sum that is a multiple of k (523) | Store `balance % k` → the first index. Start with `{0: -1}`. If a remainder comes back and `i - first index >= 2`, return true. |
| The sum of many ranges `[left, right]` (303) | An array of balances with n + 1 slots. Slot 0 is 0. The sum is `prefix[right + 1] - prefix[left]`. Each call is O(1). |
| The pivot: the sum on the left = the sum on the right (724) | The sum before i and the sum after i, without `nums[i]`. Check from the left. With the total: after = total − before − `nums[i]`. |
| The product of all numbers except `nums[i]`, without division (238) | The product before i × the product after i. Start the two products at 1. A 0 needs no special case. |
| Subarrays with a sum that is divisible by k (974) | Store the remainder `balance % k`. Two equal remainders give a sum that is divisible by k. |

## General solution

**The balance (prefix sum).** Think of a bank account. Each number is money that you add on one day. `key` is the balance today. The money that you added between two days is the later balance − the earlier balance.

```text
nums:        1   2   3
balance:  0    1   3   6
the money between the balance 1 and the balance 6: 2 + 3 = 5
```

**The method (one loop):**

```java
Map<Integer, Integer> mapSum = new HashMap<>();
mapSum.put(0, 1);                                   // the balance before index 0
int key = 0, count = 0;
for (int num : nums) {
    key = key + num;                                // 1. the balance today
    Integer val = mapSum.get(key - k);              // 2. look for key - k
    if (val != null) count = count + val;
    mapSum.put(key, mapSum.getOrDefault(key, 0) + 1);   // 3. store key
}
```

- Today's balance − earlier balance = `k`. Thus, earlier balance = `key - k`. Only this earlier balance gives the sum `k`.
- Look for `key - k` before you store `key`. If you store `key` first, `k = 0` finds an empty subarray.
- Store each balance, also if no step uses it now. A later step can need it.
- The value is a count. The same balance can occur more than one time. Each time is a different start, thus a different subarray.

**Why the other methods do not work:**
- Sort: a subarray is contiguous. Sorting changes the order.
- Two pointers from the two ends: they find pairs, not subarrays.
- Sliding window: with negative numbers, a new number can make the sum smaller. Then the rule "too small → move right, too large → move left" fails.
- Nested loop: correct, but O(n²).

**Many range sums** (303):
- Make the balances one time, before the calls. Then each range sum is one subtraction: O(1).
- Use n + 1 slots. Slot 0 is the balance before index 0: 0. Slot `i + 1` is the sum of `nums[0..i]`.
- The sum of `nums[left..right]` = slot `right + 1` − slot `left`.

```text
nums index:        0    1    2
nums:             -2    0    3
slot index:   0    1    2    3
slot:         0   -2   -2    1
sum of nums[0..2] = slot 3 - slot 0 = 1
```

**Which sum to store: one picture** (`nums = [1, 7, 3]`, the total is 11):

```text
index:                 0     1     2
nums:                  1     7     3
up to i (560):         1     8    11    with nums[i]
before i (724):        0     1     8    without nums[i]
after i (724):        10     3     0    without nums[i]
slot (303):      0     1     8    11    one more slot at the start
```

- For each i: before i + `nums[i]` + after i = the total. Row 0: 0 + 1 + 10 = 11.
- In 303, `slot[i + 1]` is the sum up to i, and `slot[i]` is the sum before i. Thus, `slot[right + 1] - slot[left]` = (the sum up to right) − (the sum before left).

**Products, not sums** (238). The same "before" and "after" as in 724, with `*` and the start 1:

```text
nums:     1    2    3    4
before:   1    1    2    6     start 1: nothing before index 0
after:   24   12    4    1     start 1: nothing after the last index
answer:  24   12    8    6     before × after

nums:    -1    1    0   -3    3
before:   1   -1   -1    0    0
after:    0    0   -9    3    1
answer:   0    0    9    0    0     the 0 is only in "before" or in "after" of the other indices
```

**The "nothing" value at the start: when and where** (238, 303, 560, 724):

| Problem | What the formula needs for index 0 | Where "nothing" goes | Length |
|---|---|---|---|
| 303 (range sums) | the sum before `left = 0` | `slot[0] = 0` | **n + 1**: one extra place |
| 560 (count subarrays) | the balance before index 0, for a subarray that starts at index 0 | `mapSum.put(0, 1)` before the loop | a map, not an array |
| 724 (pivot) | the sum before index 0 | `before[0] = 0` | n |
| 238 (product except self) | the product before index 0 | `before[0] = 1`: 1 is "nothing" for a product | n |

- Only 303 adds a place. Its queries need the sum of 0 numbers (for `left = 0`) and the sum of all n numbers (for `right = n - 1`). From 0 numbers to n numbers is n + 1 values: `slot[i]` is the sum of the first i numbers.
- 724 and 238 need "before i" only for i = 0 to n − 1: n values. The "nothing" value uses the normal index 0.
- Without the extra place, `left = 0` in 303 needs a special case. In my first 303 fix, I added `nums[left]` back instead.
- A fast test: write the answer for `left = 0`, or for a subarray that starts at index 0, by hand. If the formula needs index −1, or it does not find that subarray, add the "nothing" value.

```text
nums:          3    1    2          3 places
up to i:       3    4    6          sum(0, 1) = up[1] - up[-1]   -> no index -1
slot:     0    3    4    6          4 places: sum(0, 1) = slot[2] - slot[0] = 4 - 0 = 4
```

**Same remainder: a multiple of k** (523):
- Two balances with the same remainder `% k` differ by a multiple of k. Thus, the numbers between them add up to a multiple of k.
- A balance that does not change also counts: the numbers between add up to 0, and 0 is a multiple of k.

```text
k = 6
nums:          23     2     4
balance:   0   23    25    29
% 6:       0    5     1     5      5 comes back: 29 - 23 = 6 = 2 + 4
```

Other problems: 304 Range Sum Query 2D - Immutable, 525 Contiguous Array (count 0 as −1, then look for the same balance), 974 Subarray Sums Divisible by K.

---

## 238. Product of Array Except Self (Medium) — `0238-product-of-array-except-self.java` · `0238-product-of-array-except-self.py`

**Takeaway:** The answer is the product before i × the product after i, without `nums[i]`. Start the two products at 1. No division, and a 0 needs no special case.

https://leetcode.com/problems/product-of-array-except-self/

**The problem in short:** For each index i, return the product of all the numbers except `nums[i]`. No division, and O(n) time.

**Time:** 43 minutes, with hints.

**Method (the product before i, then the product after i):**
1. Left to right: `beforePoint[0] = 1`. For i ≥ 1: `beforePoint[i] = beforePoint[i - 1] * nums[i - 1]`.
2. Right to left, with `rightMultiply = 1`: first `result[i] = beforePoint[i] * rightMultiply`, then `rightMultiply = rightMultiply * nums[i]`.
3. Each value of `rightMultiply` is the product after i. Its start is 1: nothing is after the last index.

**Visualization:** the right-to-left pass for `[1, 2, 3, 4]` (`beforePoint = [1, 1, 2, 6]`).

```text
i   rightMultiply (used)   result[i] = before × after   rightMultiply after the step
3   1                      6 × 1  = 6                   1 × 4  = 4
2   4                      2 × 4  = 8                   4 × 3  = 12
1   12                     1 × 12 = 12                  12 × 2 = 24
0   24                     1 × 24 = 24                  24 × 1 = 24
result = [24, 12, 8, 6]
```

- The order in each step: first use `rightMultiply`, then multiply `nums[i]` into it. After the step, it is the product after i − 1.

**Complexity:** O(n) time: two passes. O(n) space for `beforePoint` (O(1) extra space if you write "before" directly into `result`).

**Errors that I made:**
- I calculated the total product, then I used `%` to "divide". `%` is the remainder, not the division: `24 % 2` is 0, not 12. With a 0 in `nums`, `% 0` crashes.
- I wanted to divide the total product. The problem does not allow division, and a 0 breaks it. I was stuck on the 0, but before × after needs no special case.
- `beforePoint[0]` stayed 0 (the default), because I did not set the start. Then I needed special cases for `i == 1` and `i == 0`. The start of a product is 1: nothing is before index 0.
- In the right-to-left pass, I multiplied by `nums[i + 1]` after I used `rightMultiply`, and the last index did not update it. Thus, `rightMultiply` was one step behind: `[1, 2, 3, 4]` gave 2 at index 2, not 8. Multiply by `nums[i]`, the current number.

**Traps:**
- "Without division": also not with `%`.
- A 0 is a normal number here. Two zeros make every answer 0.
- Use the product first, then multiply the current number into it. The other order includes `nums[i]` in its own answer.

**Improvements:**
- In the second loop, the two branches do the same thing, because `rightMultiply` is 1 at the last index. Remove the `if` and the `else`.
- Set `beforePoint[0] = 1` before the first loop, and start the loop at `i = 1`. Then the first loop needs no `if` either.
- The version with one array: write the "before" products directly into `result`, then multiply the "after" products into it. O(1) extra space.
- Remove the commented-out lines.

**Next step:** Write the version with one array and no `if`. Then try 42 Trapping Rain Water: the same "before" and "after", with the maximum.

## 303. Range Sum Query - Immutable (Easy) — `0303-range-sum-query-immutable.java` · `0303-range-sum-query-immutable.py`

**Takeaway:** The array never changes. Make the balances one time, in the constructor, with an extra 0 slot at the start. Then each sum is `slot[right + 1] - slot[left]`.

https://leetcode.com/problems/range-sum-query-immutable/

**The problem in short:** A class gets an array. Then `sumRange(left, right)` is called a maximum of 10^4 times. Each call returns the sum from `nums[left]` to `nums[right]`.

**Method (prefix sums with an extra 0 slot):**
1. Slot 0 is `[0, 0]`: the sum of no numbers.
2. For each `nums[i]`, slot `i + 1` is `[nums[i], nums[i] + the sum in slot i]`.
3. `sumRange(left, right)`: the sum up to `right` is in slot `right + 1`. The sum before `left` is in slot `left`. Return the difference.

**Visualization:** the LeetCode example.

```text
nums index:        0    1    2    3    4    5
nums:             -2    0    3   -5    2   -1
slot index:   0    1    2    3    4    5    6
slot sum:     0   -2   -2    1   -4   -2   -3

sumRange(0, 2) = slot 3 - slot 0 =  1 - 0    =  1
sumRange(2, 5) = slot 6 - slot 2 = -3 - (-2) = -1
sumRange(0, 5) = slot 6 - slot 0 = -3 - 0    = -3
```

- Slot 0 is "the sum before index 0". Thus, `left = 0` needs no special case, and no index is −1.

**Complexity:** the constructor is O(n). Each `sumRange` is O(1). O(n) space.

**Errors that I made:**
- My first version walked the range in each call: O(n) for each call. With 10^4 calls on 10^4 numbers, that is about 10^8 steps.
- `storage(left)`: `storage` is a field, not a method. Write `storage.get(left)`.
- `right.get(1)`: `right` is the `int` parameter. I meant `rightRow.get(1)`.
- `rightRow` sum − `leftRow` sum left out `nums[left]`: `sumRange(0, 0)` gave 0, not −2. My first fix added `nums[left]` back: `+ leftRow.get(0)`.
- I could not think of the extra 0 slot. With it, the sum before `nums[i]` is in slot `i`. I wrote `storage.get(i + 1)`, and the first pass crashed: slot 1 did not exist yet.
- I removed the item from the new rows, but I still read `get(SUM_POS)`, position 1. A row with one value has only position 0.
- After the shift, `sumRange` used the old indices: first `left - 1` and `right`, then `left` and `right`. `left - 1` is −1 for `left = 0`, and slot `right` misses `nums[right]`. The sum up to `nums[right]` is in slot `right + 1`.

**Traps:**
- The sum includes the two ends: `nums[left]` and `nums[right]`.
- The largest sum is 10^4 × 10^5 = 10^9. It fits in an `int`.
- The extra slot moves each index by one. Draw the two index rows (nums and slots) before you write the indices.

**Improvements:**
- The item in each row is never read. Keep only the sums.
- Use one `int[]` with `nums.length + 1` slots, not a list of lists with boxed `Integer` objects. In my test, 50 tests took 44 ms with the list rows and 5 ms with an `int[]`.
- `.intValue()` is not necessary.

**Next step:** Write the `int[]` version: `slot[i + 1] = slot[i] + nums[i]`, and `return slot[right + 1] - slot[left];`. Then try 304 Range Sum Query 2D - Immutable.

## 523. Continuous Subarray Sum (Medium) — `0523-continuous-subarray-sum.java` · `0523-continuous-subarray-sum.py`

**Takeaway:** Store `balance % k`. If a remainder comes back, the numbers between add up to a multiple of k. The map stores the first index of each remainder (a position, not a count), because the subarray needs 2 or more numbers.

https://leetcode.com/problems/continuous-subarray-sum/

**The problem in short:** Return true if a subarray with 2 or more numbers has a sum that is a multiple of k.

**Method (prefix sum + a map of remainders):**
1. Before the loop, store remainder 0 with the index −1: the "nothing" value.
2. `key = key + nums[i]`. Then `keyModByK = key % k`.
3. If the remainder is already in the map: the length is `i - first index`. If it is 2 or more, return true.
4. If not: store the remainder with `i`. Never overwrite it: the first index gives the longest subarray.
5. After the loop, return false.

**Visualization:** `[23, 2, 4, 6, 7]` with k = 6, and `[5, 0, 0, 0]` with k = 3.

```text
[23, 2, 4, 6, 7], k = 6
i   key   key % 6   map
-   0     0         {0: -1}
0   23    5         {0: -1, 5: 0}
1   25    1         {0: -1, 5: 0, 1: 1}
2   29    5         5 is in the map, with 0: 2 - 0 = 2 -> true   (2 + 4 = 6)

[5, 0, 0, 0], k = 3: the balance stays 5
i   key   key % 3   map
0   5     2         {0: -1, 2: 0}
1   5     2         1 - 0 = 1, too short. Keep 2: 0
2   5     2         2 - 0 = 2 -> true   (0 + 0 = 0, and 0 is a multiple of 3)
```

**Complexity:** O(n) time: one pass. O(min(n, k)) space: the map has a maximum of one entry for each remainder.

**What the map value means (my review):**
- 560 counts subarrays. Thus, its map stores how many times each balance appeared (an occurrence). The start is `{0: 1}`.
- 523 needs the length of a subarray. Thus, its map stores where each remainder first appeared (a position). The start is `{0: -1}` with indices, or `{0: 0}` with counts of items. Use one unit for the start and for the loop.

**Errors that I made:**
- I started with `put(0, 0)`, a count of items, but in the loop I stored the index `i`: two units in one map. `[2, 4]` with k = 6 gave false, because the distance was 1 − 0 = 1. The real length is 2. With indices, the start is `put(0, -1)`.
- I wanted to write the new index when a remainder comes back. Keep the first index. With `[1, 2, 2]` and k = 2, the new index gives 2 − 1 = 1 at the end, and the code misses `[2, 2]`.

**Traps:**
- 0 is a multiple of k. `[0, 0]` with k = 1 is true.
- A subarray with 1 number does not count: `[5]` with k = 5 is false.
- Without the "nothing" value, a subarray that starts at index 0 is lost: `[2, 4]` with k = 6.
- The limits say that the numbers are 0 or more. Thus, `key % k` is never negative. In 974, negative numbers give negative remainders.

**Improvements:**
- Keep only the remainder: `key = (key + nums[i]) % k`. Then `key` never overflows, also without the limit on the total.

**Next step:** Solve 974 Subarray Sums Divisible by K. It counts subarrays, so its map stores occurrences, like 560. Its numbers can be negative.

## 560. Subarray Sum Equals K (Medium) — `0560-subarray-sum-equals-k.java` · `0560-subarray-sum-equals-k.py`

**Takeaway:** Store each balance. At each index, look for `key - k`: each earlier balance with this value starts one subarray with the sum k.

https://leetcode.com/problems/subarray-sum-equals-k/

**Method (prefix sum + map):**
1. Before the loop, store the balance `0` one time: `mapSum.put(0, 1)`.
2. `key = key + nums[i]`.
3. Look for `key - k` in the map. If it is there, add its value to `count`.
4. Store `key`: add 1 to its value.

**Visualization:** `nums = [3, 1, -1, 2, 1]`, `k = 3`. The balance 3 occurs two times.

```text
start: balance 0, map {0:1}, count 0

i  add  balance  look for  found     count  subarrays                map after store
0   3   3         0        1 time    1      [3]                      {0:1, 3:1}
1   1   4         1        no        1      -                        {0:1, 3:1, 4:1}
2  -1   3         0        1 time    2      [3, 1, -1]               {0:1, 3:2, 4:1}
3   2   5         2        no        2      -                        {0:1, 3:2, 4:1, 5:1}
4   1   6         3        2 times   4      [1, -1, 2, 1], [2, 1]    {0:1, 3:2, 4:1, 5:1, 6:1}
answer: 4
```

At `i = 4`, the balance 3 occurred two times (after `i = 0` and after `i = 2`). Each time is a different start. Thus, the code adds `val` (2), not 1.

A subarray in the middle: `nums = [5, 1, 1, 1, 5]`, `k = 3`. At `i = 3`, the balance is 8. The code finds `8 - 3 = 5`, the balance after `i = 0`. The money between the balance 5 and the balance 8 is `1 + 1 + 1`: the subarray `[1, 1, 1]`.

**What the map means (my review):**
- The map answers one question: "How many times did this balance appear **before** the current index?" I look before I store, so the current index is not in the map yet.
- `val` is the number of earlier places where the balance was `key - k`. Each place is a different start, so each one is a different subarray that ends here. Add `val`, not 1.
- Two different counts: `count + val` counts subarrays. `map[key] + 1` counts balances: one index adds one balance.
- `val` is more than 1 only when a balance comes back to an earlier value. That needs a 0 or a negative number. With only positive numbers, each value in the map stays 1.
- Each index counts only the subarrays that **end** at it. Thus, no subarray is counted two times.
- Subarrays count by position, not by value. In `[1, -1, 1]` with k = 1, `[1]` at index 0 and `[1]` at index 2 are two subarrays. Subarrays can overlap: `[1]` at index 2 is inside `[1, -1, 1]`, and both count.

```text
[1, 1, 1, 1, 1, 1], k = 2: only positive numbers, so each value stays 1
i     0    1    2    3    4    5
key   1    2    3    4    5    6
val   -    1    1    1    1    1      count = 5

[1, -1, 1], k = 1: the balance 0 comes back
i     0    1    2
key   1    0    1
val   1    -    2      count = 3      map before i = 2: {0: 2, 1: 1}
```

**Complexity:** O(n) time. The map holds a maximum of n + 1 balances: O(n) space.

**My versions:**
1. Nested loop. O(n²) time, O(1) space. Files: `0560-subarray-sum-equals-k-nested-loop.java` · `0560-subarray-sum-equals-k-nested-loop.py`.
2. Prefix sum + map. O(n). Files: `0560-subarray-sum-equals-k.java` · `0560-subarray-sum-equals-k.py`.

**Errors that I made:**
- **Sort, then two pointers from the two ends.** A subarray is contiguous, and sorting changes the order. Two pointers from the two ends find pairs, not subarrays. Example: `[1, 2, 1]` with `k = 2` gives 1. After a sort, `[1, 1, 2]` gives 2 (wrong).
- **A sliding window.** With negative numbers, a new number can make the sum smaller. Example: `[1, -1, 1]` with `k = 1` has 3 subarrays. The window finds only 2.
- **A map of prefixes.** `mapSum.get(k)` counted only the subarrays that start at index 0. In `[1, 2, 3]` with `k = 5`, the subarray `[2, 3]` was lost.
- `if (key > k) break;` in the nested loop. With negative numbers, a later number can make the sum smaller again. `[2, -1]` with `k = 1` gave 0, not 1.
- The outer loop `i < nums.length - 1` did not start a subarray at the last index. `[1]` with `k = 1` crashed.
- `mapSum.get(k).size()` threw `NullPointerException` when no subarray had the sum `k`.
- I stored each prefix as a copied list. That is O(n²) time and memory, or more. The problem asks only for the number of subarrays.
- A map of the sums of all subarrays: approximately n² / 2 map operations. Only the sum `k` is necessary: one `count` is sufficient.
- `mapSum.get(keyRow)` used `keyRow` in its own declaration.
- `mapSum.put(key, row.add(x))`: `add` returns a `boolean`, not the list.
- `if (val)` does not compile. A condition must be a `boolean`: `if (val != null)`.
- `mapSum.put(key, )` had no value. The value is "the old value + 1": `mapSum.getOrDefault(key, 0) + 1`.
- I stored `key` only in the `if`, when `key - k` was found. Store `key` at each index.
- `if (val == null)` was the wrong condition. Add only when the map found `key - k`: `val != null`.
- `count = count + key` added the sum, not the number of subarrays. Use `count + val`.
- The map did not start with `0 → 1`. Without it, a subarray that starts at index 0 is lost.
- I read `val != null` as "not found". `!=` means "is not equal". Thus, `val != null` means that the map found `key - k`.
- In my review from memory, I wrote `result = result + 1`, not `result + numOfOccurence`. My test `[1, 1, 1]` passed, because with only positive numbers each count is 1. `[1, -1, 1]` with k = 1 gave 2, not 3.

**Traps:**
- Look for `key - k` before you store `key`. With `k = 0`, the other order counts an empty subarray: `[1]` with `k = 0` gives 1, not 0.
- Store each balance, also if no step uses it now. A later step can need it.
- Two positions can have the same balance (with zeros or negative numbers). The value counts them, and the code adds all of them.
- In Python, `if val:` is false for `None` and also for `0`. Use `if val is not None:`.

**Improvements:**
- The `if (val != null)` block can be one line: `count += mapSum.getOrDefault(key - k, 0);`.
- Change the name `key` to `balance` or `sum`. It is a sum.
- In the nested loop, `if (key == k) count++;` replaces `if (k != key) continue; count = count + 1;`.

**Next step:** Solve 560 again from an empty editor. Then try 974 Subarray Sums Divisible by K: store `balance % k`.

## 724. Find Pivot Index (Easy) — `0724-find-pivot-index.java` · `0724-find-pivot-index.py`

**Takeaway:** First decide what each stored sum means: here, the sum before i and the sum after i, without `nums[i]`. Then each step adds the neighbor, not `nums[i]`. Check from the left.

https://leetcode.com/problems/find-pivot-index/

**The problem in short:** Return the leftmost index where the sum of the numbers on its left equals the sum of the numbers on its right. The number at the index is in neither sum. If there is no such index, return −1.

**Method (two sums in rows):**
1. Each row is `[nums[i], the sum after i, the sum before i]`.
2. Right to left: the sum after the last index is 0. The sum after i = the sum after i + 1 + `nums[i + 1]`.
3. Left to right: the sum before index 0 is 0. The sum before i = the sum before i − 1 + `nums[i - 1]`. If the two sums are equal, return i.
4. If no index matches, return −1.

**Visualization:** the LeetCode example `[1, 7, 3, 6, 5, 6]`.

```text
i   item   before   after
0    1       0       27
1    7       1       20
2    3       8       17
3    6      11       11   <- the two sums are equal: return 3
4    5      17        6
5    6      22        0
```

- My first version added `nums[i]` in each step. Row 3 showed 16 (7 + 3 + 6), not 11 (1 + 7 + 3). It lost `nums[0]`, and it added the pivot itself.

**Complexity:** O(n) time: two passes. O(n) space for the rows. With the total sum, the space is O(1).

**Errors that I made:**
- I did not decide what each column means. The edges stored "the sum before" (0), but each step stored "the sum up to i, with `nums[i]`". Write the meaning in one sentence first.
- Each step added `nums[i]`, not the neighbor: `nums[i - 1]` for the sum before, `nums[i + 1]` for the sum after. Row 3 showed 16, not 11.
- I checked in the right-to-left loop. Then the first match is the rightmost pivot. LeetCode asks for the leftmost: `[0, 0, 0]` gave 2, not 0.

**Traps:**
- The number at the pivot is in neither sum.
- Index 0 and the last index can be the pivot: the empty side has the sum 0. `[2, 1, -1]` gives 0.
- Compare two `Integer` objects with `.equals()`, not `==`. I did this correctly.

**Improvements:**
- The first loop makes `nums.length + 1` rows. The last row is never used: `i < nums.length` is sufficient.
- Use the names in the check: `row.get(rightToLeftPos).equals(row.get(leftToRightPos))`, not `get(1)` and `get(2)`.
- Names that say the meaning prevent my confusion: `BEFORE_POS` and `AFTER_POS`, not `leftToRightPos` and `rightToLeftPos`.
- No rows: calculate the total, then make one pass with an `int before`. The sum after i is `total - before - nums[i]`. In my test, 200 calls with n = 10^4 took 126 ms with the rows and 4 ms with the total sum.

**Next step:** Write the total-sum version. Then solve 1991 Find the Middle Index in Array: it is the same problem.
