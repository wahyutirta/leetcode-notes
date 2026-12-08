# Sums (Two Sum, 3Sum, 3Sum Closest, 4Sum)

## General solution

**Two Sum is the odd one out:** it asks for **indices**, so you can't sort (sorting moves the numbers). Use a `HashMap` instead: for each number, check whether `target - nums[i]` was already seen. O(n).

**3Sum, 3Sum Closest, 4Sum** ask for **values**, so sorting is allowed:

1. **Sort** the array. Two pointers only work on sorted data: moving the left pointer right must give a bigger number, and moving the right pointer left a smaller one.
2. **Fix** some numbers with loops: 1 for 3Sum, 2 for 4Sum.
3. Find the last two with **two pointers from both ends**:
   - left starts right after the last fixed number, right starts at the end
   - sum too small → move left (`j++`)
   - sum too big → move right (`k--`)
   - match → save it, move **both**
4. **Skip duplicates**:
   - each fixed number: skip if it equals the value before it (for the 2nd fixed number, only compare after the 1st: `j > i + 1`)
   - after a match: move the left pointer past equal values
   - the right pointer needs no skip: the "too big" branch moves it automatically

Sorting is O(n log n), smaller than the main loops, so it is free.

| Problem | Fixed loops | Time |
|---|---|---|
| Two Sum (HashMap) | 0 | O(n) |
| 3Sum | 1 | O(n²) |
| 3Sum Closest | 1 | O(n²) |
| 4Sum | 2 | O(n³) |

---

## 1. Two Sum (Easy) — `0001-two-sum.java`

https://leetcode.com/problems/two-sum/

**Idea (my version):** check every pair with two nested loops; stop at the first pair that adds up to `target`.

**Complexity:** O(n²) time, O(1) space.

**Traps I hit:**
- `var int[] result` and `var boolean found` don't compile: `var` **replaces** the type, so write one or the other.
- `j <= nums.length` reads past the end. The last index is `length - 1`.
- Returned the **values** instead of the **indices**.

**Next: the O(n) HashMap version.**
```java
Map<Integer, Integer> seen = new HashMap<>(); // value -> index
for (int i = 0; i < nums.length; i++) {
    int complement = target - nums[i];
    if (seen.containsKey(complement)) {
        return new int[] { seen.get(complement), i };
    }
    seen.put(nums[i], i);
}
return new int[0];
```
Trade-off: O(n) extra memory for the map. The `found` flag and `break`s can also go: `return new int[] { i, j };` as soon as you find the pair.

## 15. 3Sum (Medium) — `0015-3sum.java`

https://leetcode.com/problems/3sum/

**Idea:** fix `i`, find pairs `j`, `k` with sum `-nums[i]`.

**Traps I hit:**
- 3 nested loops is O(n³) and times out (n up to 3,000).
- Duplicates: the second copy of a value searches a smaller part of what the first copy searched, so it finds the same triplets again. Skip `nums[i] == nums[i - 1]`.
- After a match, `j` can land on the same value again (`[-2, 0, 0, 2, 2]`). Skip while `nums[j] == nums[j - 1]`.
- `j != k && j < k`: `j < k` alone is enough.

## 16. 3Sum Closest (Medium) — `0016-3sum-closest.java`

https://leetcode.com/problems/3sum-closest/

**Idea:** same loops as 3Sum. Keep the sum with the smallest `|target - sum|`. An exact match can return right away.

**Traps I hit:**
- Return the **sum**, not the distance.
- Starting `closest` at `Integer.MAX_VALUE`: `target - Integer.MAX_VALUE` can overflow, and `Math.abs(Integer.MIN_VALUE)` is still negative. Start with a real sum: `nums[0] + nums[1] + nums[2]`.
- Store one `int`, not the three numbers.

## 18. 4Sum (Medium) — `0018-4sum.java`

https://leetcode.com/problems/4sum/

**Idea:** fix `i` and `j`, two pointers `k` (after `j`) and `l` (end). Compare the full sum with `target`.

**Traps I hit:**
- **Overflow:** numbers go up to 10⁹, so four of them do not fit in an `int`. Use `long`, and cast the **first** value: `(long) nums[i] + ...`. `long x = a + b + c + d;` still overflows, because the addition happens in `int` first.
- **`continue` in a `while` loop** skips the `j = j + 1` at the bottom → infinite loop. Use `for` loops: there `continue` still runs `j++`.
- **Loop bounds:** `i <= n - 4`, `j <= n - 3`. With `<`, the input `[0, 0, 0, 0]` never enters the loop.
- **No early stop** like 3Sum's `nums[i] > 0`: with negative numbers, the sum can still go down to the target.
- After a match, move **both** `k` and `l`. Keeping either one can only give a duplicate or a wrong sum.
