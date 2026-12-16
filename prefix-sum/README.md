# Prefix sum

## Tips

**For the sum of a subarray, store each balance (prefix sum). At each index, look for `key - k`.**

- The balance is the sum from index 0 to this index. The sum of a subarray is the difference of two balances: the later balance − the earlier balance.
- You want the difference `k`. Thus, at each index, look for the earlier balance `key - k`. Each earlier balance with this value starts one subarray.
- This method works with negative numbers. A sliding window does not.

| The question | Do this |
|---|---|
| The number of subarrays with the sum k (560) | A map: balance → how many times. At each index, add the value of `key - k` to the count. Then store `key`. |
| The sum of many ranges `[i, j]` (303) | An array of balances. The sum is `prefix[j + 1] - prefix[i]`. |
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

Other problems: 303 Range Sum Query - Immutable, 525 Contiguous Array (count 0 as −1, then look for the same balance), 523 Continuous Subarray Sum, 974 Subarray Sums Divisible by K.

---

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
