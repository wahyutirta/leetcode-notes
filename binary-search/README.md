# Binary search

**Template:** [Template H: binary search](../TEMPLATES.md#template-h-binary-search) for 35. **Cards:** [Binary search](../CARDS.md#binary-search).

## Tips

**On sorted data, look at the middle value. Then remove the half that cannot contain the result.**

- Move the indices `low` and `high`. Do not use slices.
- Calculate `mid = low + (high - low) / 2`. This calculation cannot overflow.
- If the array does not contain the target, `low` is the insert position (35).

## General solution

Use this method on sorted data. Look at the middle value. Then remove the half that cannot contain the result. Each step makes the range half as large. Thus, the time is O(log n).

Do not cut the array into slices. Keep two indices on the original array:

```java
int low = 0;
int high = nums.length - 1;
while (low <= high) {
    int mid = low + (high - low) / 2;   // the same value as (low + high) / 2, but it cannot overflow
    if (nums[mid] == target) {
        return mid;
    } else if (nums[mid] < target) {
        low = mid + 1;                  // the result is on the right side
    } else {
        high = mid - 1;                 // the result is on the left side
    }
}
return low;                             // not found: low is the insert position of target
```

- `low` and `high` are always real positions. You do not add offsets. You do not need special cases for 0 or 1 elements.
- If the array does not contain the target, the loop stops with `low` on the first value that is larger than `target`. This is the insert position.
- A slice (`Arrays.copyOfRange`) copies half of the array at each level: n/2 + n/4 + … = O(n). Thus, the time is not O(log n) any more.

The same loop, with small changes, solves 704 Binary Search, 34 Find First and Last Position, 69 Sqrt(x), and 33 Search in Rotated Sorted Array. The O(log(m + n)) version of 4 Median is a binary search on a cut. 4 Median is in [two-pointers](../two-pointers/), because my solution uses a merge walk.

---

## 35. Search Insert Position (Easy) — `0035-search-insert-position.java` · `0035-search-insert-position.py`

**Takeaway:** Remove the half that cannot contain the target. If the target is not there, `low` is the insert position.

https://leetcode.com/problems/search-insert-position/

**Method (my version, recursive slices):** Compare `target` with `nums[middle - 1]`, and remove the half that cannot contain the insert position. If `target` is larger, search the right slice, and add `middle` to the result, because the right slice starts at `middle`. If `target` is smaller, search the left slice.
- If the two values are equal, the result is `middle - 1`.
- Base cases: For an empty slice, return `0`. For a slice with one number, return `0` if `target <= nums[0]`. Otherwise, return `1`.

**Visualization:** `nums = [1, 3, 5, 6]`, `target = 7`. The result is the sum of the values in the last column.

```text
call  slice          middle  compare                   next step               adds
1     [1, 3, 5, 6]   2       nums[1] = 3,  7 > 3       right slice [5, 6]      + 2
2     [5, 6]         1       nums[0] = 5,  7 > 5       right slice [6]         + 1
3     [6]            -       one number,   7 > 6       return 1                + 1
                                                                       result:   4
```

With `target = 2`, call 1 compares `2 < 3`. The left slice is `[1]` (`nums[1] = 3` is not in it). Then `2 > 1` returns `1`, and nothing is added. The result is `1`.

**Complexity:** O(n) time and O(n) space, because each level copies a slice. The problem asks for O(log n).

**Errors that I made:**
- **Offsets:** An index in a slice starts at the start of the slice. The right slice starts at `middle`. Thus, add `middle`. The left slice starts at `0`. Thus, add nothing. My first version added `middle` on the two sides.
- **One number:** `return middle - 1` always gave `-1`, because `middle` is `0` there. Only two results are possible: `0` (the target goes before the number or on it) and `1` (the target goes after it). With `==` instead of `<=`, a smaller target gave `1`.
- **Empty slice:** The left slice of `[1, 3]` with the target `0` is `[]`. Then `nums[middle - 1]` became `nums[-1]`, and Java threw `ArrayIndexOutOfBoundsException`. An empty slice means "insert at 0".
- **Found case:** The code examines `nums[middle - 1]`. Thus, the index is `middle - 1`, not `middle`.
- **Test inputs:** `[1, 3, 5, 6]` with all targets from `0` to `7` (results `0 0 1 1 2 2 3 4`), `[1, 3, 5]` with `4` → `2`, and `[1, 3]` with `0` → `0`.

**Improvements:**
- The code does not use `positionTarget`. Remove it.
- Write the one-number block as one line: `return target <= nums[0] ? 0 : 1;`

**Next step:** Write the `low` / `high` version above. It uses the same left-or-right method. But it does not copy the array, and it has no offsets and no base cases. Its time is O(log n).
