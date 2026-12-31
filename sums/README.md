# Sums (Two Sum, 3Sum, 3Sum Closest, 4Sum)

**Template:** [Template D: two pointers](../TEMPLATES.md#template-d-two-pointers) for 15, 16 and 18, and [Template F: hash map](../TEMPLATES.md#template-f-hash-map) for 1. **Cards:** [Sums](../CARDS.md#sums).

## Tips

**Sort the array. Hold some numbers with loops. Then find the last two numbers with two pointers from the two ends.**

| The question | Do this |
|---|---|
| Find the indices of two numbers with the sum `target` (1) | Do not sort, because a sort moves the indices. Use a `HashMap`. For each number, examine if you already found `target - nums[i]`. |
| Find all sets of 3 numbers with the sum 0 (15) | Sort. Hold 1 number. Use two pointers on the numbers after it. |
| Find the sum of 3 numbers that is nearest to `target` (16) | Use the same loops as 15. Keep the sum with the smallest distance to `target`. |
| Find all sets of 4 numbers with the sum `target` (18) | Sort. Hold 2 numbers. Use two pointers. Calculate the sum as a `long`. |

- If a held number is equal to the number before it, go to the next number. Then the results have no duplicates.

## General solution

**Two Sum is different:** it asks for **indices**. Thus, you cannot sort the array, because a sort moves the numbers. Use a `HashMap`. For each number, examine if you already found `target - nums[i]`. This is O(n).

**3Sum, 3Sum Closest and 4Sum** ask for **values**. Thus, you can sort the array:

1. **Sort** the array. Two pointers work only on sorted data. When the left pointer moves right, the number must become larger. When the right pointer moves left, the number must become smaller.
2. **Hold** some numbers with loops: 1 number for 3Sum, 2 numbers for 4Sum.
3. Find the last two numbers with **two pointers from the two ends**:
   - The left pointer starts immediately after the last held number. The right pointer starts at the end.
   - If the sum is too small, move the left pointer (`j++`).
   - If the sum is too large, move the right pointer (`k--`).
   - If the sum is correct, save the result and move **the two** pointers.
4. **Do not use duplicates again**:
   - If a held number is equal to the value before it, go to the next number. For the second held number, compare only after the first held number: `j > i + 1`.
   - After a match, move the left pointer past all equal values.
   - The right pointer does not need this step. The "too large" branch moves it.

The sort is O(n log n). This is less than the time of the main loops. Thus, the sort does not change the total time.

| Problem | Held numbers | Time |
|---|---|---|
| Two Sum (HashMap) | 0 | O(n) |
| 3Sum | 1 | O(n²) |
| 3Sum Closest | 1 | O(n²) |
| 4Sum | 2 | O(n³) |

The other types of two pointers (read and write, expand from the center, merge walk) are in [two-pointers](../two-pointers/).

---

## 1. Two Sum (Easy) — `0001-two-sum.java` · `0001-two-sum.py`

**Takeaway:** The question asks for indices. Thus, do not sort. Look for `target - nums[i]` in a `HashMap`.

https://leetcode.com/problems/two-sum/

**Method (my version):** Examine all pairs with two nested loops. Stop at the first pair with the sum `target`.

**Visualization:** `nums = [3, 2, 4]`, `target = 6`.

```text
i  j  nums[i] + nums[j]  result
0  1  3 + 2 = 5          no
0  2  3 + 4 = 7          no
1  2  2 + 4 = 6          found: return [1, 2] (the indices)
```

**Complexity:** O(n²) time, O(1) space.

**Errors that I made:**
- `var int[] result` and `var boolean found` do not compile. `var` **replaces** the type. Write one of the two, not both.
- `j <= nums.length` reads after the end. The last index is `length - 1`.
- I returned the **values**, not the **indices**.

**Next step: the O(n) HashMap version.**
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
Disadvantage: the map uses O(n) more memory. You can also remove the `found` flag and the `break` statements. Use `return new int[] { i, j };` immediately when you find the pair.

## 15. 3Sum (Medium) — `0015-3sum.java` · `0015-3sum.py`

**Takeaway:** Sort, hold 1 number, and find the pairs with two pointers. Skip equal values to prevent duplicates.

https://leetcode.com/problems/3sum/

**Method:** Sort the array, and hold `i`. Two pointers `j` and `k` find the pairs with the sum `-nums[i]`: if the sum is too small, move `j`, and if it is too large, move `k`. Skip a value of `i` that is equal to the value before it.

**Visualization:** `nums = [-1, 0, 1, 2, -1, -4]`, sorted `[-4, -1, -1, 0, 1, 2]`.

```text
i  j  k  nums[i] + nums[j] + nums[k]  action
0  1  5  -4 + -1 + 2 = -3             too small: j++
0  2  5  -4 + -1 + 2 = -3             too small: j++
0  3  5  -4 +  0 + 2 = -2             too small: j++
0  4  5  -4 +  1 + 2 = -1             too small: j++   (j == k: next i)
1  2  5  -1 + -1 + 2 =  0             save [-1, -1, 2], j++, k--
1  3  4  -1 +  0 + 1 =  0             save [-1, 0, 1], j++, k--   (j > k: next i)
2  -  -  nums[2] == nums[1]           skip duplicate i
3  4  5   0 +  1 + 2 =  3             too large: k--   (j == k: end)
```

**Complexity:** O(n²) time. The sort uses O(log n) to O(n) extra space, and the output is not counted.

**Errors that I made:**
- 3 nested loops are O(n³). This is too slow, because n can be as large as 3,000.
- Duplicates: the second copy of a value searches a smaller part of the same range. Thus, it finds the same triplets again. If `nums[i] == nums[i - 1]`, go to the next `i`.
- After a match, `j` can stop on the same value again (`[-2, 0, 0, 2, 2]`). Move `j` while `nums[j] == nums[j - 1]`.
- In `j != k && j < k`, only `j < k` is necessary.

## 16. 3Sum Closest (Medium) — `0016-3sum-closest.java` · `0016-3sum-closest.py`

**Takeaway:** Use the loops of 3Sum. Keep the sum with the smallest distance to `target`.

https://leetcode.com/problems/3sum-closest/

**Method:** Use the same loops as 3Sum. Keep the sum with the smallest `|target - sum|`. If a sum is equal to the target, return it immediately.

**Visualization:** `nums = [-1, 2, 1, -4]`, `target = 1`, sorted `[-4, -1, 1, 2]`. The first `closest` is `-4 + -1 + 1 = -4`.

```text
i  j  k  sum           spread (target - sum)  closest  action
0  1  3  -4 + -1 + 2 = -3   4                 -3       spread > 0: j++
0  2  3  -4 +  1 + 2 = -1   2                 -1       spread > 0: j++   (j == k: next i)
1  2  3  -1 +  1 + 2 =  2  -1                  2       spread < 0: k--   (j == k: end)
return 2
```

**Complexity:** O(n²) time. The sort uses O(log n) to O(n) extra space.

**Errors that I made:**
- Return the **sum**, not the distance.
- Do not set the first `closest` to `Integer.MAX_VALUE`. `target - Integer.MAX_VALUE` can cause an overflow, and `Math.abs(Integer.MIN_VALUE)` is a negative value. Start with a real sum: `nums[0] + nums[1] + nums[2]`.
- Store one `int`, not the three numbers.

## 18. 4Sum (Medium) — `0018-4sum.java` · `0018-4sum.py`

**Takeaway:** Hold 2 numbers, and find the pairs with two pointers. Calculate the sum as a `long`.

https://leetcode.com/problems/4sum/

**Method:** Hold `i` and `j`. Use two pointers: `k` (after `j`) and `l` (at the end). Compare the full sum, as a `long`, with `target`.

**Visualization:** `nums = [1, 0, -1, 0, -2, 2]`, `target = 0`, sorted `[-2, -1, 0, 0, 1, 2]`.

```text
i  j  k  l  sum                  action
0  1  2  5  -2 + -1 + 0 + 2 = -1  too small: k++
0  1  3  5  -2 + -1 + 0 + 2 = -1  too small: k++
0  1  4  5  -2 + -1 + 1 + 2 =  0  save [-2, -1, 1, 2], k++, l--
0  2  3  5  -2 +  0 + 0 + 2 =  0  save [-2, 0, 0, 2], k++, l--
0  3  -  -  nums[3] == nums[2]    skip duplicate j
1  2  3  5  -1 +  0 + 0 + 2 =  1  too large: l--
1  2  3  4  -1 +  0 + 0 + 1 =  0  save [-1, 0, 0, 1], k++, l--
1  3  -  -  nums[3] == nums[2]    skip duplicate j
2  3  4  5   0 +  0 + 1 + 2 =  3  too large: l--   (k == l: end)
```

**Complexity:** O(n³) time. The sort uses O(log n) to O(n) extra space.

**Errors that I made:**
- **Overflow:** the numbers can be as large as 10⁹. The sum of four of these numbers is too large for an `int`. Use `long`, and cast the **first** value: `(long) nums[i] + ...`. `long x = a + b + c + d;` also causes an overflow, because Java adds the values as `int` first.
- **`continue` in a `while` loop** does not do the `j = j + 1` at the bottom. The result is an infinite loop. Use `for` loops. In a `for` loop, `continue` still does `j++`.
- **Loop limits:** use `i <= n - 4` and `j <= n - 3`. With `<`, the loop does not start for the input `[0, 0, 0, 0]`.
- **Do not stop early** as in 3Sum (`nums[i] > 0`). Negative numbers can make the sum smaller. Thus, the sum can still become equal to the target.
- After a match, move **the two** pointers `k` and `l`. If one pointer stays, the result is a duplicate or an incorrect sum.

**Improvements: early exits.** After the sort, do these checks for each `i`:
- If `(long) nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3] > target`, use `break`. This is the smallest sum that remains, and all subsequent values of `i` are larger.
- If `(long) nums[i] + nums[n - 3] + nums[n - 2] + nums[n - 1] < target`, use `continue`. The largest sum with this `i` is also too small.

The same two checks also work for `j`. The 3Sum check `nums[i] > 0` is not safe with negative numbers. These checks are safe, because they use real sums.
