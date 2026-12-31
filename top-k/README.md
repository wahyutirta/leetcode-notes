# Top k

**Template:** [Template B: heap and top k](../TEMPLATES.md#template-b-heap-and-top-k) for 347, 621, 703, 767, 973 and 1046. **Cards:** [Top k](../CARDS.md#top-k).

## Tips

**To find the top k items, keep only k candidates in a min-heap, or put the items in buckets by their count.**

- A min-heap with a maximum of k items keeps the k best items. If the heap has k + 1 items, `poll()` removes the worst item. That item cannot be in the top k.
- If the key is a count, the count is between 1 and n. Then use the count as an index. You do not have to sort or compare.
- `PriorityQueue` is a min-heap: `peek()` gives the smallest item. To get the k-th largest with `peek()`, keep only the k largest items (703).
- If each step needs the largest item again, use a max-heap of all items. The heap is the set of items that are left: you do not change the array (1046).
- If a heap holds keys and a map holds the items, poll one key for each item, or put each key in the heap only one time. Better: put the item itself in the heap, and compare by its key (973).
- A task in cooldown is not in the heap. It waits in a queue with its ready box: the box where it ran + n + 1. All tasks wait the same n, so the front of the queue is always ready first (621).
- If you must build the answer, keep the letter in the heap item, not only the count (767). In 621, the count was enough.

| The question | Do this |
|---|---|
| The k most frequent numbers (347) | Count each number. Then use buckets (O(n)), or a min-heap with a maximum of k numbers (O(n log k)). |
| The k largest items, or the k-th largest item (215) | A min-heap with a maximum of k items. The top of the heap is the k-th largest item. |
| The k-th largest item after each new number (703) | The same min-heap, as a field of the class. It lives between the calls. Return `peek()`. |
| The k closest points (973) | A heap ordered by `x*x + y*y`, then `poll()` k times. A max-heap with a maximum of k items is faster: O(n log k). |
| The two largest items in each turn, until one item is left (1046) | A max-heap: `new PriorityQueue<>(Collections.reverseOrder())`. Each turn: `poll()` two times, then add the result back. |
| The least time to run tasks with a cooldown n (621) | A max-heap of counts and a waiting queue of `[count left, ready box]`. When the heap is empty, jump to the ready box of the front. Faster: the formula. |
| Put letters in an order with no equal neighbors (767) | 621 with n = 1: a max-heap of `[letter, count left]`, and a waiting queue with the ready position i + 2. If the heap is empty and no letter is ready for the next position, return `""`. |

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

**Top k in a stream** (703):
- The heap is a field of the class. It lives between the calls.
- Each call adds one number. If the heap has k + 1 numbers, `poll()` removes the smallest. Then `peek()` is the k-th largest.
- A number that is not bigger than the top can never be the answer again. k numbers are already bigger or equal, and numbers are never removed.

```text
k = 3, nums = [4, 5, 8, 2]
start      [4, 5, 8]      2 is removed: 3 numbers are bigger
add(3)     [4, 5, 8]      3 is removed     -> 4
add(5)     [5, 5, 8]      4 is removed     -> 5
add(10)    [5, 8, 10]     5 is removed     -> 5
add(9)     [8, 9, 10]     5 is removed     -> 8
add(4)     [8, 9, 10]     4 is removed     -> 8
```

**The largest item again and again** (1046):
- Put all items in a max-heap. The heap is the set of items that are left.
- Each turn: `poll()` the two largest items. If the result is more than 0, add it back.
- The loop runs while the heap has 2 or more items. Each turn removes at least one item, so the loop stops.

```text
[2, 7, 4, 1, 8, 1]
poll 8, 7 -> add 1      heap: 4 2 1 1 1
poll 4, 2 -> add 2      heap: 2 1 1 1
poll 2, 1 -> add 1      heap: 1 1 1
poll 1, 1 -> 0: nothing heap: 1
one stone is left: 1
```

**Keys in the heap, items in a map** (973):
- If the heap holds only keys (the distances), equal keys are a trap. A map from a key to one item loses the other items with the same key.
- A map from a key to a list of items works, but the counts must match: the heap holds the key one time for each item, so each `poll()` takes exactly one item.
- Simpler: put the item itself in the heap, and let the comparator calculate its key: `new PriorityQueue<int[]>((a, b) -> Integer.compare(a[0]*a[0] + a[1]*a[1], b[0]*b[0] + b[1]*b[1]))`.

```text
points [1,0] [0,1] [3,3]
heap of distances: 1 1 4.24     (1 is there two times: one time for each point)
map: 1 -> [1,0] [0,1]    4.24 -> [3,3]
poll 1 -> [1,0]    poll 1 -> [0,1]    poll 4.24 -> [3,3]
```

**A heap with a cooldown** (621):
- Time is a row of boxes. A box holds one task, or nothing (idle).
- The heap holds the counts of the tasks that can run now. Take the largest count first.
- After a task runs in box b, it waits in a queue until box b + n + 1. It goes back into the heap at that box.
- When the heap is empty, the next boxes are empty until the front of the queue is ready. Jump straight to that box.

```text
tasks = AAABBB, n = 2
box:   1   2   3   4   5   6   7   8
       A   B   _   A   B   _   A   B        A runs in box 1: ready in box 1 + 2 + 1 = 4
```

**The formula** (the 1 ms solutions): the task with the most copies decides the shape.

```text
A _ _ | A _ _ | A        (most - 1) groups of (n + 1) boxes, then the last group
A B _ | A B _ | A B      the tasks with the most copies all go into the last group
```

- The answer is `max(tasks.length, (most - 1) * (n + 1) + ties)`. `ties` is the number of tasks with the most copies.
- If many different tasks fill all the gaps, there is no idle time, and the answer is `tasks.length`.

**No equal neighbors: a cooldown of 1** (767):
- The same heap and waiting queue as 621. The ready position is i + 2.
- The heap item keeps the letter, because the answer is the string itself.
- Not possible: the next position has no ready letter. A fast test before the loop: if a letter has more than (length + 1) / 2 copies, return `""`.
- The O(n) way, with no heap: put the most common letter on the positions 0, 2, 4, …. Then put the other letters on the free even positions, then on 1, 3, 5, ….

```text
"aaabbc"
positions:   0  1  2  3  4  5
a (3):       a     a     a          the most common letter first, on the even positions
b (2):          b     b             the even positions are full: go on with 1, 3, 5
c (1):                      c
result:      a  b  a  b  a  c
```

Other problems: 215 Kth Largest Element in an Array, 692 Top K Frequent Words, 451 Sort Characters By Frequency (buckets), 1985 Find the Kth Largest Integer in the Array.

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

## 621. Task Scheduler (Medium) — `0621-task-scheduler.java` · `0621-task-scheduler.py`

**Takeaway:** One loop is one box (one unit of time). A max-heap holds the counts. A task in cooldown waits in a queue with its ready box (the box where it ran + n + 1). When nothing can run, jump to the next ready box.

https://leetcode.com/problems/task-scheduler/

**The problem in short:** Each task takes one unit of time. The same letter needs at least n units between two runs. Return the least number of units, idle units included.

**Method (a max-heap of counts and a waiting queue):**
1. Count the letters in an `int[26]`. Put each count that is more than 0 into a max-heap.
2. Each loop is one box: `num = num + 1`.
3. If the heap is empty, jump: `num` = the ready box of the front of the queue.
4. Move each waiting item with a ready box `<= num` back into the heap.
5. `poll()` the largest count and subtract 1. If it is still more than 0, it waits: `[count left, num + n + 1]`.
6. Stop when the heap and the queue are both empty. `num` is the answer.

**Visualization:** `tasks = AAABBB`, `n = 2`.

```text
box  move back   runs   heap after   waiting after: [count left, ready box]
1    —           3      [3]          [2, 4]
2    —           3      []           [2, 4] [2, 5]
3    jump to 4: [2, 4] goes back
4    [2, 4]      2      []           [2, 5] [1, 7]
5    [2, 5]      2      []           [1, 7] [1, 8]
6    jump to 7: [1, 7] goes back
7    [1, 7]      1      []           [1, 8]
8    [1, 8]      1      []           —        stop: num = 8
```

- Box 3 and box 6 are empty. The code does not visit them: it jumps from box 2 to box 4, and from box 5 to box 7.
- The heap holds only counts. The letter does not matter: A and B are both "3".

**Complexity:** O(T log 26) for T tasks: each run is one heap operation, and the heap has a maximum of 26 counts. The jump skips the empty boxes. The formula is O(T).

**My path:**
1. A box-by-box simulation with a countdown for each waiting task. It was correct, but slow: one loop for each box, the empty boxes too. On 10^4 × A with n = 100, that is about 1 million boxes (28.7 ms in my test).
2. Store the ready box instead of a countdown, and jump over the empty boxes. The same test took about 1.3 ms.
3. Count with an `int[26]`, and put the counts in the heap, not the letters. The same test took about 0.5 ms. On LeetCode, my version with the map was at about 38 ms. The fastest solutions use the formula (1 to 4 ms).

**Errors that I made:**
- My first heap was `PriorityQueue<Integer>`, but its comparator called `taskCounter.get(a)` on a map with `Character` keys. `get` with an `Integer` returns `null`.
- `while (!heap.isEmpty()) heap.peek();` never stopped: `peek()` does not remove the item.
- The comparator made a min-heap: the task with the fewest left came first. Take the most left first.
- My rounds version took all tasks in each round and counted the rounds, not the boxes. It had no idle boxes: `AAABBB`, n = 2 gave 3, not 8.
- I thought that a queue in an `ArrayDeque` uses `push` and `pop`. They make a stack. A queue uses `offer` (or `add`) and `poll`.
- I stored each waiting task as a map with one entry. `keySet()` gave a set, not the task. An `int[]` pair is simpler.
- I tried to move ready tasks out of the queue with a for-each loop. A for-each loop cannot remove items. Use `while` with `peek()` and `poll()`.
- `while (true)` had no `break`, so `return num;` was unreachable: a compile error.
- The empty box: when every task that is left was waiting, the heap was empty, `poll()` gave `null`, and the code crashed.
- Finished tasks went into the waiting queue. Later, the comparator called `get` on a removed key and crashed. A finished task must not wait.
- I stored `n` (how many boxes to wait), not the ready box (`num + n + 1`). The task came back too early.
- My first `int[26]` index was `'A' - task`. It is negative for each letter after A. Use `task - 'A'`.
- My first versions visited each empty box one at a time. That is too slow when n is large.

**Traps:**
- The answer counts the empty boxes too.
- After the last task, there is no idle time: stop when no task is left.
- A task with 0 left must not go back into the heap or the queue.
- `n = 0` means no cooldown: the answer is `tasks.length`.

**Improvements:**
- The empty `if (taskLeft == 0) { }` can go: write `if (taskLeft > 0)` and add the pair.
- `int currentTask = heap.poll();`: `Integer` is not necessary.
- The fastest version: the formula, with one pass that counts the letters.

**Next step:** Write the formula version. Then solve 767 Reorganize String: the same max-heap, with the cooldown 1.

## 703. Kth Largest Element in a Stream (Easy) — `0703-kth-largest-element-in-a-stream.java` · `0703-kth-largest-element-in-a-stream.py`

**Takeaway:** Keep a min-heap with only the k largest numbers, as a field of the class. Its top is the k-th largest.

https://leetcode.com/problems/kth-largest-element-in-a-stream/

**The problem in short:** A class gets k and a list of numbers. Then `add(val)` gives one more number. After each `add`, return the k-th largest number so far.

**Method (min-heap with a maximum of k numbers):**
1. The constructor puts the numbers of `nums` into the heap. When the heap has k numbers, a new number goes in only if it is bigger than the top. Then `poll()` removes the top first.
2. `add(val)`: if the heap has k numbers and `val` is bigger than the top, `poll()`, then add `val`. If the heap has fewer than k numbers, add `val`.
3. Return `peek()`.

**Visualization:** the LeetCode example, k = 3.

```text
constructor: 4, 5, 8 go in (the size is less than 3).
             2 is not bigger than the top (4): skip it.
heap [4, 5, 8], top 4

call      val > top?      heap after     returns
add(3)    3 > 4: no       [4, 5, 8]      4
add(5)    5 > 4: yes      [5, 5, 8]      5
add(10)   10 > 5: yes     [5, 8, 10]     5
add(9)    9 > 5: yes      [8, 9, 10]     8
add(4)    4 > 8: no       [8, 9, 10]     8
```

**Complexity:** the constructor is O(n log k). Each `add` is O(log k). O(k) space.

**Errors that I made:**
- I thought that I must write the heap myself. Java has one: `PriorityQueue`.
- I wanted to `peek()` many times to find the k-th largest. `peek()` shows only the top. To see deeper, you must remove items.
- I thought that the top of the heap with the 3 largest numbers is the largest. `PriorityQueue` is a min-heap: the top is the smallest. With 8, 5 and 4 in the heap, the top is 4, and 4 is the 3rd largest.
- I wanted a max-heap with `Collections.reverseOrder()`. Then each `add` must remove k - 1 items to see the k-th largest.
- I thought that all numbers must stay in the heap ("k = 3 means some value is missing"). A number that has k bigger numbers can never be the answer again, because numbers are never removed. Remove it.
- I asked if `add` can return `null`. An `int` cannot be `null`. Also, the limit `k <= nums.length + 1` makes sure that `add` always has an answer.
- I looked for `empty()`. `PriorityQueue` has `isEmpty()`. Only `Stack` has `empty()`.

**Traps:**
- In the LeetCode input, the first list holds the arguments of the constructor: `[3, [4, 5, 8, 2]]` is k = 3 and `nums = [4, 5, 8, 2]`. The `null` in the output is for the constructor.
- `nums` can be empty, and the heap can start with k - 1 numbers. The first `add` fills it.
- Equal numbers count separately: in `[8, 7, 7, 7]`, the 2nd, the 3rd and the 4th largest are all 7.

**Improvements:**
- `(a, b) -> Integer.compare(a, b)` is the default order. `new PriorityQueue<>()` does the same.
- In `add`, `!storage.isEmpty()` is not necessary: `size() == maxSize` and `maxSize >= 1` mean that the heap is not empty. Also, `storage.isEmpty() ||` is not necessary: an empty heap has `size() < maxSize`.
- A shorter `add`: `storage.add(val); if (storage.size() > maxSize) storage.poll(); return storage.peek();`. Then the constructor can call `add(num)` for each number.
- In the constructor, `storage.size() < k` is clearer than `storage.size() != k`.
- Change the names: `storage` to `heap`, and `maxSize` to `k`.

**Next step:** Solve 215 Kth Largest Element in an Array with the same min-heap. Then try 973 K Closest Points to Origin.

## 767. Reorganize String (Medium) — `0767-reorganize-string.java` · `0767-reorganize-string.py`

**Takeaway:** It is 621 with n = 1: a letter placed at position i is ready again at i + 2. Keep the letter in the heap item, because you build the string. If no letter is ready for the next position, the order is not possible.

https://leetcode.com/problems/reorganize-string/

**The problem in short:** Put the letters of s in an order where no two neighbors are equal. Return that string, or `""` if no such order exists.

**Method (621 with n = 1):**
1. Count the letters in an `int[26]`. Put `[letter, count, 0]` in a max-heap ordered by the count.
2. At each position i: move the waiting letters with a ready position `<= i` back into the heap.
3. `poll()` the letter with the most left, and put it at position i. If it still has copies left, it waits: `[letter, count left, i + 2]`.
4. After `i++`: if the heap is empty and the waiting letter is not ready at i, stop. The order is not possible.
5. If the result is shorter than s, return `""`.

**Visualization:** `"aab"` and `"aaab"`.

```text
"aab"     i   heap before    put   waiting after
          0   [a2, b1]       a     [a, 1, ready 2]
          1   [b1]           b     [a, 1, ready 2]       heap empty, a ready at 2: go on
          2   [a1]           a     —                     result "aba"

"aaab"    0   [a3, b1]       a     [a, 2, ready 2]
          1   [b1]           b     [a, 2, ready 2]
          2   [a2]           a     [a, 1, ready 4]       heap empty, a ready at 4, not 3: stop
          result "aba" is shorter than "aaab": return ""
```

**Complexity:** O(n log 26) = O(n): each position is one heap operation, and the heap has a maximum of 26 letters. O(n) space for the result.

**Errors that I made:**
- I named the constant `COUNTER_POS`, but the comparator used `COUNT_POS`: a compile error. Use one name.

**Traps:**
- The heap must keep the letter. A count alone cannot build the string.
- A string with one letter is already correct.
- Not possible means that one letter has too many copies: more than (length + 1) / 2.

**Improvements:**
- `if (toPoll[COUNTER_POS] > 0)` is always true, because only letters with copies left go into the queue. You can remove it.
- Do not filter the empty characters at the end. Check `i == s.length()` after the loop, then return `new String(charResult)`.
- Check "most copies > (length + 1) / 2" before the loop, and return `""` at once.
- The O(n) version with the even positions needs no heap and no queue.

**Next step:** Write the O(n) version with the even positions. Then solve 1054 Distant Barcodes: the same problem with numbers.

## 973. K Closest Points to Origin (Medium) — `0973-k-closest-points-to-origin.java` · `0973-k-closest-points-to-origin.py`

**Takeaway:** Put the points themselves in a heap, ordered by `x*x + y*y` as an `int`, and poll k times. The limits make the `int` safe. If the heap holds only the distances, equal distances are the trap: each poll must match exactly one point.

https://leetcode.com/problems/k-closest-points-to-origin/

**The problem in short:** Return the k points that are nearest to (0, 0). The order of the k points does not matter.

**Time:** about 45 minutes (start 8:15).

**Method (a heap of points, ordered by `x*x + y*y`):**
1. Make a `PriorityQueue<int[]>` with a comparator: `Integer.compare(a[0]*a[0] + a[1]*a[1], b[0]*b[0] + b[1]*b[1])`.
2. Add each point.
3. `poll()` k times. The nearest points come out first.

**Why `int` and `Integer.compare` are safe:** `-10^4 <= x, y <= 10^4`, so `x*x + y*y` is a maximum of 2 × 10^8. The largest `int` is about 2.1 × 10^9. I saw this in the limits.

**My versions:**
1. A heap of distances and a map `distance → deque of points`, with `Math.sqrt` as a `double`. Each distance is in the heap one time for each point. Thus, each poll matches exactly one point, and the deque is never empty. Files: `0973-k-closest-points-to-origin-map.java` · `0973-k-closest-points-to-origin-map.py`.
2. A heap of points, ordered by `x*x + y*y` as an `int`. No map, no square root. Equal distances are no problem: each point is its own item. Files: `0973-k-closest-points-to-origin.java` · `0973-k-closest-points-to-origin.py`.

**Visualization (version 1, the map):** the tie case `[[1,0], [0,1], [3,3]]`, k = 3.

```text
heap of distances: 1, 1, 4.24      map: 1 -> [1,0] [0,1]    4.24 -> [3,3]

i   poll    deque before        result[i]
0   1       [1,0] [0,1]         [1,0]
1   1       [0,1]               [0,1]
2   4.24    [3,3]               [3,3]
```

- My attempts 2 and 3 used `peek()`, and they called `poll()` only when the deque was empty. Then the second copy of 1 came up with an empty deque, and the code crashed.

**Complexity:** the two versions are O(n log n) time: n heap operations to add, and k to poll. O(n) space.

**Errors that I made:**
- My comparator for `Double` was `(a,b) Integer.compare(a,b)`: the `->` and a `)` were missing, and `Integer.compare` is for `int`. Use `Double.compare(a, b)`, or no comparator: the natural order of `Double` is already from small to large.
- My first attempt used `Map<Double, int[]>`. Two points with the same distance wrote over each other: `[[1,0], [-1,0]]` with k = 2 gave one point two times.
- Attempts 2 and 3: the heap held each distance one time for each point, but the `else` branch polled only one copy. Then `peek()` gave the second copy, its list was empty, and the code crashed on `[[1,0], [0,1], [3,3]]` with k = 3. A change from `List` to `ArrayDeque` only changed the name of the error. The fix: poll one time for each point.
- I thought that the code was correct, because LeetCode accepted it. The hidden tests did not have this tie pattern: my random test crashed on 4,725 of 20,000 small inputs. Add a custom testcase with ties.
- In version 2 (the heap of points), I first kept `PriorityQueue<Double>` with a comparator that reads `a[0]`. That gave 10 compile errors (`array required, but Double found`). The type in `<>` decides the type of `a` and `b`: `PriorityQueue<int[]>`.

**Traps:**
- Equal distances: `[1,0]` and `[0,1]`, or `[1,0]` and `[-1,0]`.
- The answer can be in any order.
- The square root is not necessary: if a² < b², then a < b. `x*x + y*y` is a maximum of 2 × 10^8, so it fits in an `int`.

**Improvements:**
- In the `else` branch, `mapDistance.put(distance, item)` is not necessary: `item` is already the deque in the map, and `add` changes it.
- `mapDistance.computeIfAbsent(distance, d -> new ArrayDeque<>()).add(point);` replaces the `if` and the `else`.
- Version 2 is the clean version: no map, no square root and no `double`.
- In version 2, `for (int[] point : points) p.add(point);` and `result[i] = p.poll();` are shorter.
- A max-heap with a maximum of k points gives O(n log k): poll the farthest point when the heap has k + 1 points.

**Next step:** Write the max-heap version with a maximum of k points. Then solve 215 Kth Largest Element in an Array.

## 1046. Last Stone Weight (Easy) — `1046-last-stone-weight.java` · `1046-last-stone-weight.py`

**Takeaway:** A max-heap holds the stones that are left. Each turn: `poll()` the two heaviest, and add the difference back if it is more than 0. The heap replaces the array of the example.

https://leetcode.com/problems/last-stone-weight/

**The problem in short:** In each turn, smash the two heaviest stones. Equal stones are both destroyed. If not, the heavier stone gets the difference as its new weight. Return the weight of the last stone, or 0.

**Method (a max-heap of all stones):**
1. Put all stones in a max-heap.
2. While the heap has 2 or more stones: `poll()` the two heaviest. If the difference is more than 0, add it back.
3. Return the top, or 0 if the heap is empty.

**Visualization:** the LeetCode example `[2, 7, 4, 1, 8, 1]`.

```text
turn   poll       difference   heap after (any order)
1      8, 7       1            4 2 1 1 1
2      4, 2       2            2 1 1 1
3      2, 1       1            1 1 1
4      1, 1       0: nothing   1
the heap has 1 stone: return 1
```

- The heap is the same as the array in LeetCode's explanation. Only the order is different, and the order does not matter: `poll()` always gives the heaviest stone.

**Complexity:** O(n log n): each turn removes at least one stone, and each heap operation is O(log n). O(n) space.

**Errors that I made:**
- I thought that I must change the array, as in LeetCode's explanation. The array in the explanation is only a picture of the stones that are left. The heap is that picture.
- My first version added a stone of weight 0 when two stones were equal. LeetCode removes both stones. The answer was correct, because a 0 changes no result, but it costs extra turns. Add the difference only if it is more than 0.

**Traps:**
- The heaviest stone comes first, so the difference is never negative: `Math.abs` is not necessary.
- If no stone is left, return 0. `peek()` on an empty heap returns `null`.
- The order of the stones does not matter. Only the two heaviest stones matter in each turn.

**Improvements:**
- `Collections.reverseOrder()` does the same as `(a, b) -> Integer.compare(b, a)`.
- `int firstStone = maxWeightHeap.poll();`: `.intValue()` is not necessary.
- `firstStone - secondStone` without `Math.abs`.
- With only 30 stones, a sort in each turn also works. The heap is the clean way, and it is fast for large inputs too.

**Next step:** Solve 215 Kth Largest Element in an Array. Then try 1985 Find the Kth Largest Integer in the Array.
