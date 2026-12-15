# Top k

## Tips

**To find the top k items, keep only k candidates in a min-heap, or put the items in buckets by their count.**

- A min-heap with a maximum of k items keeps the k best items. If the heap has k + 1 items, `poll()` removes the worst item. That item cannot be in the top k.
- If the key is a count, the count is between 1 and n. Then use the count as an index. You do not have to sort or compare.

| The question | Do this |
|---|---|
| The k most frequent numbers (347) | Count each number. Then use buckets (O(n)), or a min-heap with a maximum of k numbers (O(n log k)). |
| The k largest items, or the k-th largest item (215) | A min-heap with a maximum of k items. The top of the heap is the k-th largest item. |
| The k closest points (973) | A max-heap of the distances with a maximum of k items. `poll()` removes the point that is farthest. |

## General solution

**Heap.** A heap gives the smallest item (min-heap) or the largest item (max-heap) in O(log n). In Java, use `PriorityQueue`. In Python, use `heapq`. A heap is not sorted: a for-each loop over a heap does not give the items in order.

```java
// min-heap by count: the lowest count is at the top
PriorityQueue<Integer> heap = new PriorityQueue<>(
    (a, b) -> Integer.compare(count.get(a), count.get(b))
);
// max-heap by count: change the order of a and b
//     (a, b) -> Integer.compare(count.get(b), count.get(a))
```

| Java `PriorityQueue` | Python `heapq` | Time |
|---|---|---|
| `heap.add(x)` | `heapq.heappush(heap, x)` | O(log n) |
| `heap.poll()` | `heapq.heappop(heap)` | O(log n) |
| `heap.peek()` | `heap[0]` | O(1) |
| `heap.size()` | `len(heap)` | O(1) |

`Integer.compare(x, y)` returns a negative number if `x < y`, 0 if `x == y`, and a positive number if `x > y`. In a comparator, a negative result puts `a` first. Use only the sign of the result.

In Python, `heapq` is a min-heap, and it has no comparator. Push a tuple `(count, num)`: Python compares the first item of the tuples first. For a max-heap, push `(-count, num)`.

**Min-heap with a maximum of k items** (O(n log k)):
1. Add each item to the min-heap.
2. If the heap has k + 1 items, do `poll()`. It removes the lowest item. That item cannot be in the top k.
3. At the end, the heap has the top k items.

The heap type and the size limit must agree:

| Comparator | `if (size() > k) poll()` | Result |
|---|---|---|
| min-heap: `compare(get(a), get(b))` | yes | correct, O(n log k) |
| max-heap: `compare(get(b), get(a))` | no: `poll()` k times at the end | correct, O(n log n) |
| max-heap: `compare(get(b), get(a))` | yes | **wrong**: `poll()` removes the most frequent item |

**Buckets** (O(n)). Use this method if the key is a small integer in a known range. A count is between 1 and n. Make n + 1 buckets. Each bucket is a list, because two items can have the same count. Put each item in the bucket of its count. Then read the buckets from the highest index to the lowest.

Other problems: 215 Kth Largest Element in an Array, 692 Top K Frequent Words, 703 Kth Largest Element in a Stream, 973 K Closest Points to Origin, 451 Sort Characters By Frequency (buckets).

---

## 347. Top K Frequent Elements (Medium) — `0347-top-k-frequent-elements.java` · `0347-top-k-frequent-elements.py`

**Takeaway:** A count is between 1 and n. Use the count as the index of a bucket, and read the buckets from the highest count.

https://leetcode.com/problems/top-k-frequent-elements/

**Method (bucket sort):** Count each number in a map. Make n + 1 buckets: a list of lists. Put each number in the bucket of its count. Then read the buckets from the highest index to the lowest, and add the numbers to the result. Stop when the result has k numbers.

**Visualization:** `nums = [1, 1, 1, 2, 2, 3]`, `k = 2`.

```text
counts:   1: 3   2: 2   3: 1
buckets:  [1] = [3]   [2] = [2]   [3] = [1]   [0], [4], [5], [6] are empty
read 6, 5, 4: empty
read 3: add 1   result [1]
read 2: add 2   result [1, 2]   kFill = 2 = k: stop
```

**Complexity:** O(n) time. The counting, the filling of the buckets and the reading of the buckets are each O(n). O(n) space.

**The answer is unique.** LeetCode says this. Thus, the problem has no rule for equal counts. If a bucket had more numbers than the free positions in the result, the answer would not be unique. `if (kFill == k) break;` stops the loop in that case. In a live interview, ask: "If two numbers have the same count, which one do I return?"

**My versions:**
1. Map + max-heap with all numbers. Then `poll()` k times. O(n log n). Files: `0347-top-k-frequent-elements-heap.java` · `0347-top-k-frequent-elements-heap.py`. `heapq` in Python is a min-heap. Thus, the Python version pushes `(-count, num)`.
2. Bucket sort. O(n). Files: `0347-top-k-frequent-elements.java` · `0347-top-k-frequent-elements.py`.

**Errors that I made:**
- **The comparator did not compile.** The `;` was inside the parentheses of `new PriorityQueue<>(...)`, and the `;` after `)` was missing.
- `int count = countMap.get(i);`: an `int` cannot be `null`. For a new number, `get` returns `null`, and Java throws `NullPointerException`. Use `Integer count`.
- `maxHeap.size` is not correct: `size()` is a method. `maxHeap.pool()` is not correct: the name of the method is `poll()`.
- `return maxHeap.toArray();` gives an `Object[]`, not an `int[]`. Make an `int[]` with k positions, and fill it with `poll()` in a loop.
- `size() > k + 1` kept k + 1 numbers in the heap. Keep a maximum of k: `size() > k`.
- **A max-heap with the size limit.** `poll()` removes the top. In a max-heap, the top is the most frequent number. Thus, the heap kept the k **least** frequent numbers. For `[1, 1, 1, 2, 2, 3]` and `k = 2`, the result was `[2, 3]`, not `[1, 2]`.
- `peek()` does not remove the top. Thus, all positions of the result got the same number. Use `poll()`.
- I changed the loop into a comment, but the `add` was in that loop. The heap was empty, and `poll()` gave `null`. Java cannot put `null` into an `int` position.
- `for (int i; ...)`: `i` had no start value. Java gives the error "variable i might not have been initialized".
- **Bucket sort with an `int[]`.** I used the count as the index of an `int[]`. Two numbers with the same count wrote to the same position, and the second number removed the first. A bucket must be a list.

**Traps:**
- `Integer.compare(x, y)` gives the order (a negative number, 0 or a positive number), not a `boolean`.
- Do not change the counts after you add the numbers to the heap. The comparator reads `countMap`. Here, the counts are complete before the first `add`.
- `new List<Integer>[n]` is not permitted in Java. `new List[n]` gives a warning ("unchecked conversion"), and each position starts as `null`. A `List<List<Integer>>` with n + 1 empty lists has no warning and no `null`.

**Improvements:**
- Change the name `bucketNumsLength` to `bucketIndex`. It is an index, not a length.
- `if (rows.size() != 0)` is not necessary. A `for` loop over an empty list does nothing.
- `item.intValue()` is not necessary. Java changes the `Integer` into an `int` automatically.
- `countMap.put(i, countMap.getOrDefault(i, 0) + 1);` replaces the `if` / `else`.

**Next step:** Write the min-heap with a maximum of k numbers: `Integer.compare(countMap.get(a), countMap.get(b))`, and `if (minHeap.size() > k) minHeap.poll();`. O(n log k).
