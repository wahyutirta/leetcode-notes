# Binary search

## General solution

On sorted data, look at the middle and throw away the half that can't hold the answer. Each step halves the range → O(log n).

Keep two indices on the original array instead of cutting it into slices:

```java
int low = 0;
int high = nums.length - 1;
while (low <= high) {
    int mid = low + (high - low) / 2;   // same as (low + high) / 2, but can't overflow
    if (nums[mid] == target) {
        return mid;
    } else if (nums[mid] < target) {
        low = mid + 1;                  // the answer is to the right
    } else {
        high = mid - 1;                 // the answer is to the left
    }
}
return low;                             // not found: low is where target would go
```

- `low` and `high` are always real positions: no offsets to add, and no special cases for 0 or 1 elements.
- When the target isn't there, the loop ends with `low` on the first value bigger than `target`: the insert position.
- Slicing (`Arrays.copyOfRange`) copies half the array at every level: n/2 + n/4 + … = O(n), so it isn't O(log n) anymore.

The same loop, with small changes, solves 704 Binary Search, 34 Find First and Last Position, 69 Sqrt(x), and 33 Search in Rotated Sorted Array. 4 Median's O(log(m + n)) version is a binary search on a cut.

---

## 35. Search Insert Position (Easy) — `0035-search-insert-position.java` · `0035-search-insert-position.py`

https://leetcode.com/problems/search-insert-position/

**Idea (my version, recursive slices):** compare `target` with `nums[middle - 1]`.
- equal → found at `middle - 1`
- `target` bigger → recurse on the right slice and add `middle`
- `target` smaller → recurse on the left slice
- base cases: empty slice → `0`; one number left → `0` if `target <= nums[0]`, else `1`

**Complexity:** O(n) time and O(n) space, because every level copies a slice. The problem asks for O(log n).

**Traps I hit:**
- **Offsets:** an index from a slice counts from where the slice starts. The right slice starts at `middle` → add `middle`. The left slice starts at `0` → add nothing. I first added `middle` on both sides.
- **One number left:** `return middle - 1` always gave `-1` (`middle` is `0` there). The only possible answers are `0` (target goes before it or on it) and `1` (after it). With `==` instead of `<=`, a smaller target got `1`.
- **Empty slice:** going left from `[1, 3]` with target `0` gives `[]`, and `nums[middle - 1]` became `nums[-1]` → `ArrayIndexOutOfBoundsException`. An empty slice means "insert at 0".
- **Found case:** the value checked is `nums[middle - 1]`, so its index is `middle - 1`, not `middle`.
- **Test inputs:** `[1, 3, 5, 6]` with every target from `0` to `7` (answers `0 0 1 1 2 2 3 4`), `[1, 3, 5]` with `4` → `2`, and `[1, 3]` with `0` → `0`.

**Possible improvements:**
- `positionTarget` is never used.
- The one-number block can be one line: `return target <= nums[0] ? 0 : 1;`

**Next:** the `low` / `high` version above. Same left-or-right idea, but no copies, no offsets, no base cases, and O(log n).
