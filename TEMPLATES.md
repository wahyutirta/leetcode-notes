# Templates

One template for each group of problems with the same idea. Each template has these parts:

- **PATTERN:** the idea that all the problems of the group share.
- **SIGNALS:** the words in the question that point to this group.
- **SKELETON:** the code that the problems share. If the logic of a problem does not merge with the skeleton, the problem has its own **CORE CODE**.
- **TRAPS** and **IMPROVEMENTS.**

Before I solve a new problem, I read the template of its group. After I solve it, I add the problem to the template. One small card for each problem is in [CARDS.md](CARDS.md).

| Template | Problems |
|---|---|
| [A: monotonic stack](#template-a-monotonic-stack) | 402, 496, 503, 739, 853, 901 |
| [B: heap and top k](#template-b-heap-and-top-k) | 347, 621, 703, 767, 973, 1046 |
| [C: prefix sum](#template-c-prefix-sum) | 238, 303, 523, 560, 724 |
| [D: two pointers](#template-d-two-pointers) | 4, 5, 11, 15, 16, 18, 26, 27 |
| [E: math and simulation](#template-e-math-and-simulation) | 6, 7, 8, 9, 12, 13 |
| [F: hash map](#template-f-hash-map) | 1, 49, 242 |
| [G: sliding window](#template-g-sliding-window) | 3, 28 |
| [H: binary search](#template-h-binary-search) | 35 |
| [I: linked list](#template-i-linked-list) | 2, 19, 21, 206 |
| [J: backtracking](#template-j-backtracking) | 17, 22 |
| [K: stack basics](#template-k-stack-basics) | 20, 155 |
| [L: keep the answer so far](#template-l-keep-the-answer-so-far) | 14, 2672 |
| [Tricks to remember](#tricks-to-remember) | the facts that a template cannot give |

## Template A: monotonic stack

Family: [stack](stack/). Problems: 739, 503, 496, 901, 853, 402.

```text
Template A = monotonic stack (739, 503, 496, 901, 853, 402)

PATTERN: A new value pops the older values that it beats.
         The stack keeps only the values that can still matter.
SIGNALS: "next greater / next warmer", "how many days until",
         "days in a row, back from today", "catch up / fleet",
         "remove k digits, smallest"

SKELETON (all 6 share this loop):
    Deque<Integer> stack = new ArrayDeque<>();
    for (int i = 0; i < n; i++) {
        while (!stack.isEmpty() && NEW BEATS TOP) {
            int top = stack.pop();
            // ON POP
        }
        stack.push(i);
    }

WHAT CHANGES IN THE LOOP:
    problem  push            new beats top                 on pop
    739      index           temps[top] < temps[i]         answer[top] = i - top
    503      index (i < n)   nums[top] < nums[i % n]       answer[top] = nums[i % n]
    496      value           top < nums2[i]                map.put(top, nums2[i])
    901      [price, span]   top price <= price            span += top span
    853      [pos, time]     top time <= car time          nothing: the car joins the fleet
    402      digit           count < k && top > digit      count++: the digit is deleted

BEFORE OR AFTER THE LOOP:
    503  Arrays.fill(answer, -1). Loop i < 2 * n.
    496  After: result[j] = map.getOrDefault(nums1[j], -1).
    901  No for loop: each next(price) call is one step. Start span = 1.
         Push [price, span]. Return span.
    853  Before: [position, time = (double) (target - position) / speed].
         Sort by position, from the back. After: return stack.size().
    402  After: pop until k digits are removed. Build with
         descendingIterator(). Skip '0' while the answer is empty. Empty -> "0".

TRAPS:
    - If the answer is a distance, push the index, not the value (739).
    - Decide what an equal value does: 739 pops only a warmer day (<),
      901 and 853 pop equal values too (<=).
    - Fill "not found" before the loop (503).
    - 853: cast to double before you divide.
    - ArrayDeque reads from top to bottom (402).

IMPROVEMENTS:
    - 853 from the front: no stack. One fleetTime variable. A larger time
      starts a new fleet.
```

## Template B: heap and top k

Family: [top-k](top-k/). Problems: 347, 703, 1046, 973, 621, 767.

```text
Template B = heap / top k (347, 703, 1046, 973, 621, 767)

PATTERN: Always take the biggest (or smallest) item that is left.
         A heap gives it in O(log n).
SIGNALS: "k largest / k-th largest", "k most frequent", "k closest",
         "the two heaviest each turn", "cooldown n / no two neighbors the same"

SKELETON (347, 973, 1046 share this):
    PriorityQueue<T> heap = new PriorityQueue<>(
            (a, b) -> Integer.compare(KEY(b), KEY(a)));  // max-heap; swap a, b for min
    for (T item : items) heap.add(item);
    for (int i = 0; i < k; i++) result[i] = heap.poll();

WHAT CHANGES:
    problem  item     key                    heap   loop
    347      number   countMap.get(number)   max    poll k times
    973      point    x*x + y*y              min    poll k times
    1046     stone    weight                 max    while size >= 2: poll 2,
                                                    add the difference if > 0.
                                                    Then return heap.isEmpty() ? 0 : heap.peek();

CORE CODE (does not merge):
    703 Kth Largest in a Stream: min-heap of size k, as a class field
        if (heap.size() < k) heap.add(val);
        else if (heap.peek() < val) { heap.poll(); heap.add(val); }
        return heap.peek();

    347 Top K Frequent, buckets (no heap): index = count
        int filled = 0;
        for (int num : countMap.keySet()) buckets.get(countMap.get(num)).add(num);
        for (int c = n; filled < k; c--)
            for (int num : buckets.get(c)) if (filled < k) result[filled++] = num;

    621 Task Scheduler: max-heap of counts + waiting queue [count left, ready box]
        int box = 0; Deque<int[]> waiting = new ArrayDeque<>();
        while (true) {
            box++;
            if (heap.isEmpty()) box = waiting.peek()[1];        // jump
            while (!waiting.isEmpty() && waiting.peek()[1] <= box)
                heap.add(waiting.poll()[0]);
            int left = heap.poll() - 1;
            if (left > 0) waiting.add(new int[] { left, box + n + 1 });
            if (heap.isEmpty() && waiting.isEmpty()) break;
        }
        return box;

    767 Reorganize String: 621 with n = 1. The item is [letter, count, ready].
        // before the loop: int i = 0; char[] result = new char[s.length()];
        while (!waiting.isEmpty() && waiting.peek()[READY] <= i) heap.add(waiting.poll());
        int[] curr = heap.poll();
        result[i] = (char) curr[LETTER];
        if (curr[COUNT] - 1 > 0) waiting.add(new int[] { curr[LETTER], curr[COUNT] - 1, i + 2 });
        i++;
        if (heap.isEmpty() && waiting.isEmpty()) break;
        if (heap.isEmpty() && waiting.peek()[READY] > i) break;  // not possible
        // after the loop: result is a char[], so check i, not the length of result
        if (i < s.length()) return "";
        return new String(result);

TRAPS:
    - Java PriorityQueue is a min-heap by default.
    - Use Integer.compare, not b - a. If the key can be bigger than int,
      use Long.compare and cast: (long) a[0] * a[0] (973).
    - Keep the item, not only the key, if you return the item (973, 767).
    - A queue uses add/poll, not push/pop. A for-each loop cannot remove (621).
    - peek() and poll() on an empty heap give null (621, 1046).

IMPROVEMENTS:
    - 621: max(tasks.length, (most - 1) * (n + 1) + ties).
    - 767: O(n) with no heap. Put the most common letter on 0, 2, 4, ...
```

## Template C: prefix sum

Family: [prefix-sum](prefix-sum/). Problems: 303, 724, 238, 560, 523. Next: 974.

```text
Template C = prefix sum (303, 724, 238, 560, 523, then 974)

PATTERN: Keep a running sum, so you never add the same numbers two times.
SIGNALS: "sum of the range [left, right]", "left sum equals right sum",
         "product except self", "number of subarrays with sum k",
         "divisible by k / multiple of k"

FIRST: write what the stored sum means, in one sentence.
    the sum means                           start           step
    up to i, with nums[i] (560)             balance = 0     balance += nums[i]
    before i, without nums[i] (724, 238)    before[0] = 0   before[i] = before[i-1] + nums[i-1]
    after i, without nums[i] (724, 238)     after[n-1] = 0  after[i] = after[i+1] + nums[i+1]
    extra 0 slot (303)                      slot[0] = 0     slot[i+1] = slot[i] + nums[i]
    For a product (238): start at 1, and use * instead of +.

SECOND, for a map: decide what the map value means.
    the question asks               the map value                  start
    how many subarrays (560, 974)   how many times (occurrence)    {0: 1}
    a length (523)                  the first index (position)     {0: -1}

CORE CODE (no shared skeleton):
    303 Range Sum Query: n + 1 places
        int[] slot = new int[n + 1];                // slot[0] = 0
        for (int i = 0; i < n; i++) slot[i + 1] = slot[i] + nums[i];
        return slot[right + 1] - slot[left];

    724 Pivot Index: the sum after i, then the sum before i
        int[] before = new int[n], after = new int[n];   // before[0] = 0, after[n - 1] = 0
        for (int i = n - 2; i >= 0; i--) after[i]  = after[i + 1]  + nums[i + 1];
        for (int i = 1; i < n; i++)      before[i] = before[i - 1] + nums[i - 1];
        for (int i = 0; i < n; i++)      if (before[i] == after[i]) return i;
        return -1;                                  // no pivot

    238 Product Except Self: the product before i x the product after i
        int[] before = new int[n], result = new int[n];
        before[0] = 1;
        for (int i = 1; i < n; i++) before[i] = before[i - 1] * nums[i - 1];
        int after = 1;
        for (int i = n - 1; i >= 0; i--) { result[i] = before[i] * after; after *= nums[i]; }

    560 Subarray Sum Equals K: a map of balances, {0: 1} first
        // before the loop: int balance = 0, count = 0; map.put(0, 1);
        balance += nums[i];
        count += map.getOrDefault(balance - k, 0);            // look first
        map.put(balance, map.getOrDefault(balance, 0) + 1);   // then store

    523 Continuous Subarray Sum: a map of remainders -> the first index, {0: -1} first
        // before the loop: int key = 0; map.put(0, -1);
        key += nums[i];
        Integer first = map.get(key % k);
        if (first != null) { if (i - first >= 2) return true; }   // the same remainder again
        else map.put(key % k, i);                                 // only the first index
    974 Subarray Sums Divisible by K: ______ (fill after you solve it)

TRAPS:
    - Start with the "nothing" value: 0 for a sum, 1 for a product,
      {0: 1} in the map.
    - If the sum at i does not include nums[i] (724, 238), the step uses the
      neighbor: nums[i - 1] for before, nums[i + 1] for after.
      In 303, 523 and 560, the step adds nums[i].
    - 560: add the map value, not 1.
    - 523: one unit in the map. Indices: start {0: -1}. Counts of items: {0: 0}.
    - 523: do not overwrite the first index. It gives the longest subarray.
    - Negative numbers: a sliding window fails. A prefix sum works.

IMPROVEMENTS:
    - 724: no arrays. after = total - before - nums[i]. 4 ms instead of 126 ms.
    - 523: key = (key + nums[i]) % k. Then key never overflows.
```

## Template D: two pointers

Families: [two-pointers](two-pointers/), [sums](sums/) (15, 16, 18), [palindrome](palindrome/) (5).

```text
Template D = two pointers (11, 15, 16, 18, 26, 27, 4, 5)

PATTERN: Give each pointer one job. Move each pointer in one direction only.
         Then one pass is O(n). Outer loops multiply it:
         15, 16 and 5 are O(n^2), and 18 is O(n^3).
SIGNALS: "sorted", "pair / triplet / quadruplet with sum", "closest sum",
         "most water / widest", "in place, return the new length",
         "two sorted arrays", "palindromic substring"

WHEN TO SORT:
    - Sort if the answer is about values (a sum, a triplet) and you move
      the pointers by "too small: left++, too big: right--" (15, 16, 18).
      This works only in a sorted array: left++ never gives a smaller
      number, right-- never gives a bigger number. With duplicates, the
      number can stay the same.
    - Don't sort if the answer is about positions: the width (11) or the
      indices (1). Sorting moves the items, so the positions are lost.
    - Don't sort if the input is already sorted (26, 4), or if the order
      doesn't matter (27).

SHAPE 1: FROM THE TWO ENDS (11, 15, 16, 18 share this loop)
    int left = 0, right = n - 1;
    while (left < right) {
        // use nums[left] and nums[right]
        if (MOVE LEFT) left++;
        else right--;
    }

WHAT CHANGES:
    11  No sort. best = max(best, min(h[left], h[right]) * (right - left)).
        Move the pointer of the shorter line.
    15  Sort. Outer loop i, skip equal nums[i]. left = i + 1, right = n - 1.
        sum == 0: add, left++, right--, skip equal nums[left].
        sum > 0: right--. sum < 0: left++.
    16  Like 15, but keep the sum closest to target. Equal: return it.
    18  Like 15, with two outer loops i and j. Add the 4 numbers as long.

SHAPE 2: READ AND WRITE (core code, does not merge)
    26 Remove Duplicates: i = the last value kept, j reads every value
        int i = 0, j = 0;
        while (j < n) {
            if (nums[i] == nums[j]) j++;
            else { i++; nums[i] = nums[j]; }                // move, then write
        }
        return i + 1;

    27 Remove Element: i = the next slot to fill, j looks for a value to keep
        int i = 0, j = 0;
        while (j < n && i < n) {
            if (nums[i] != val) { if (i == j) j++; i++; }   // slot i is already good
            else if (nums[j] == val) j++;                   // j looks further
            else { nums[i] = nums[j]; nums[j] = val; i++; } // swap the good value in
        }
        return i;

SHAPE 3: MERGE WALK (core code)
    4 Median of Two Sorted Arrays: one pointer for each array
        int total = n1 + n2; boolean isEven = total % 2 == 0;
        int p1 = 0, p2 = 0, prev = 0, curr = 0;
        for (int i = 0; i <= total / 2; i++) {
            prev = curr;
            if (p1 < n1 && p2 < n2) curr = (nums1[p1] <= nums2[p2]) ? nums1[p1++] : nums2[p2++];
            else if (p1 < n1)       curr = nums1[p1++];
            else                    curr = nums2[p2++];
        }
        return isEven ? (prev + curr) / 2.0 : curr;

SHAPE 4: EXPAND FROM THE CENTER (core code)
    5 Longest Palindromic Substring: two centers for each i
        for (int i = 0; i < n; i++) { expand(i, i); expand(i, i + 1); }  // odd, even
        // in expand:
        while (left >= 0 && right < n && s.charAt(left) == s.charAt(right)) {
            left--; right++;
        }

TRAPS:
    - 4, 11, 16, 26: exactly one pointer moves in each step. Use if / else:
      two separate ifs can both run (4).
      15, 18: after a match, both pointers move.
    - Skip duplicates two times: the outer value, and after a match (15, 18).
      In 18, the inner skip is j > i + 1, not j > 0.
    - 16: start closest with the first 3 numbers, not 0.
    - 18: 4 ints can overflow. Add them as long.
    - "Move, then write" returns i + 1 (26). "Write, then move" returns i (27).
    - 4: (prev + curr) / 2 with ints removes the .5. Divide by 2.0.

IMPROVEMENTS:
    - 27: one loop, write then move:
          for (int j = 0; j < n; j++) if (nums[j] != val) nums[i++] = nums[j];
    - 4: O(log(min(m, n))) with a binary search for the cut.
    - 5: keep only the start and the length in the loop.
         Call substring one time at the end.
```

## Template E: math and simulation

Families: [math-and-simulation](math-and-simulation/), [palindrome](palindrome/) (9).

```text
Template E = math and simulation (6, 7, 8, 9, 12, 13)

PATTERN: Work one digit or one symbol at a time, with / and %.
         Watch the int range.
SIGNALS: "reverse the digits", "32-bit signed integer", "string to integer",
         "palindrome number", "Roman numeral", "zigzag / numRows"

CORE CODE (no shared skeleton):
    7 Reverse Integer: digits with %, read them back as a long
        String result = "";
        if (x == 0) return 0;                      // or the String is empty, and parseLong crashes
        long carry = (x < 0) ? -(long) x : x;
        while (carry > 0) { result = result + (carry % 10); carry = carry / 10; }  // a String
        long value = Long.parseLong(result);       // add "-" first for a negative x
        if (value > Integer.MAX_VALUE || value < Integer.MIN_VALUE) return 0;

    8 String to Integer: strip, a sign only at index 0, then digits
        String input = s.strip(); int sign = 1; long result = 0;
        for (int i = 0; i < input.length(); i++) {
            char c = input.charAt(i);
            if (i == 0 && (c == '+' || c == '-')) { sign = (c == '-') ? -1 : 1; continue; }
            if (c < '0' || c > '9') break;
            result = result * 10 + (c - '0');                   // result is a long
            if (result * sign > Integer.MAX_VALUE) return Integer.MAX_VALUE;
            if (result * sign < Integer.MIN_VALUE) return Integer.MIN_VALUE;
        }
        return (int) (result * sign);

    9 Palindrome Number: the first digit with / power, the last with % 10
        if (x < 0) return false;
        int power = 1;
        while (x / power >= 10) power *= 10;
        while (power != 0) {
            if (x / power != x % 10) return false;
            x = (x % power) / 10;                // remove the first and the last digit
            power = power / 100;
        }

    12 Integer to Roman: one decimal place at a time, with (one, five, ten)
        String result = "";
        result += digit(num / 1000, "M", "M", "M");  num %= 1000;
        result += digit(num / 100,  "C", "D", "M");  num %= 100;
        result += digit(num / 10,   "X", "L", "C");  num %= 10;
        result += digit(num,        "I", "V", "X");
        // digit(d): 0 -> "", 4 -> one+five, 9 -> one+ten,
        //           5..8 -> five + (d-5) x one, 1..3 -> d x one

    13 Roman to Integer: subtract a symbol that is smaller than the next one
        int num = 0;
        for (int i = 0; i < n; i++) {
            int v = value(s.charAt(i));
            if (i < n - 1 && v < value(s.charAt(i + 1))) num -= v;
            else num += v;
        }

    6 Zigzag Conversion: one row at a time
        int pos = 0; char[] result = new char[n];
        int cycle = (numRows == 1) ? 1 : 2 * numRows - 2;
        for (int r = 0; r < numRows; r++)
            for (int i = 0; i < n; i++) {
                int step = i % cycle;
                int row = (step < numRows) ? step : cycle - step;   // down, then up
                if (row == r) result[pos++] = s.charAt(i);
            }

TRAPS:
    - The int range is -2147483648 to 2147483647. -x of the minimum does not
      fit in an int: cast to long first (7).
    - 8: check the range at each digit, not only at the end.
    - 8: a sign is valid only at index 0. "+-12" gives 0.
    - 9: a negative number is never a palindrome.
    - 12: 4 and 9 are the special cases: IV, IX, XL, XC, CD, CM.
    - 6: numRows == 1 gives a cycle of 0, and i % 0 crashes.

IMPROVEMENTS:
    - 7: no String: result = result * 10 + digit. Check the range before
      the multiplication.
    - 8: no long: check before the multiplication.
    - 6: O(n): ______ (fill after you write it)
```

## Template F: hash map

Families: [anagram](anagram/), [sums](sums/) (1).

```text
Template F = hash map: count, key, lookup (242, 49, 1)

PATTERN: Turn each item into a key. Equal keys mean the same group.
         A map finds a key in O(1), so you need no second loop to look
         for it (242, 49). The code for 1 below still has two loops: see
         IMPROVEMENTS.
SIGNALS: "anagram", "group", "same letters", "two numbers add up to target",
         "return the indices"

CORE CODE:
    242 Valid Anagram: the key is the letter counts, as text
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        return Arrays.toString(count);            // compare the keys of s and t

    49 Group Anagrams: the key is the sorted letters
        // before the loop: Map<String, List<String>> map = new HashMap<>();
        char[] chars = s.toCharArray(); Arrays.sort(chars);
        String key = new String(chars);
        List<String> group = map.get(key);
        if (group == null) map.put(key, new ArrayList<>(List.of(s)));
        else group.add(s);
        // at the end: return new ArrayList<>(map.values());

    1 Two Sum: all pairs (your way, O(n^2))
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                if (nums[i] + nums[j] == target) return new int[] { i, j };

TRAPS:
    - The key is Arrays.toString(count). count.toString() gives the address
      of the array, not its values.
    - c - 'a' works only for lowercase letters.
    - 1: j starts at i + 1, so a number is not used with itself.

IMPROVEMENTS:
    - 1: O(n) with a HashMap: value -> index.
    - 242: one int[26]: +1 for s, -1 for t. Then all counts must be 0.
    - 49: use the counting key of 242: O(k) for each word, not O(k log k).
```

## Template G: sliding window

Family: [sliding-window](sliding-window/).

```text
Template G = sliding window (3, 28)

PATTERN: A window [left, right] moves forward on the string.
         3: each pointer moves forward only, so the time is O(n).
         28: the window moves forward, but j starts again at 0 for each i,
         so the time is O(n x m).
SIGNALS: "substring", "longest ... without repeating", "first occurrence",
         "contiguous"

CORE CODE:
    3 Longest Substring Without Repeating: a set holds the window
        Set<Character> set = new HashSet<>();
        int left = 0, right = 0, longest = 0;
        while (right < n) {
            char c = s.charAt(right);
            if (set.contains(c)) { set.remove(s.charAt(left)); left++; }  // shrink
            else { set.add(c); right++; }                                 // grow
            longest = Math.max(longest, set.size());
        }

    28 First Occurrence: a window of fixed size, compare each character
        for (int i = 0; i + m <= n; i++) {
            int j;
            for (j = 0; j < m; j++) if (haystack.charAt(i + j) != needle.charAt(j)) break;
            if (j == m) return i;
        }
        return -1;

TRAPS:
    - 3: each step grows or shrinks, not both.
    - 28: stop at i + m <= n, or charAt(i + j) goes past the end.
    - 28: declare j before the for loop, so you can read it after the loop.

IMPROVEMENTS:
    - 3: you used Strings and String.join(...).length(). A Set<Character>
      and set.size() give the same number with no new Strings.
    - 3: store the last index of each character in a map. Then left jumps
      in one step.
```

## Template H: binary search

Family: [binary-search](binary-search/).

```text
Template H = binary search (35)

PATTERN: Each step looks at the middle and keeps only the half that can
         hold the answer.
SIGNALS: "sorted", "O(log n)", "insert position", "find the target"

CORE CODE:
    35 Search Insert Position: recursive calls on half slices (your way)
        int n = nums.length, middle = n / 2;
        if (nums.length == 0) return 0;
        if (nums.length == 1) return (target <= nums[0]) ? 0 : 1;
        if (nums[middle - 1] == target) return middle - 1;
        if (target > nums[middle - 1])
            return middle + findNum(Arrays.copyOfRange(nums, middle, n), target);
        return findNum(Arrays.copyOfRange(nums, 0, middle - 1), target);

TRAPS:
    - The right half needs an offset: add middle to its result.
    - An empty slice must return 0.
    - copyOfRange copies the array: the time is O(n), not O(log n).

IMPROVEMENTS:
    - low / high indices, no copies, no offsets: O(log n).
```

## Template I: linked list

Family: [linked-list](linked-list/).

```text
Template I = linked list (2, 19, 21, 206)

PATTERN: Walk with node pointers. Decide the order of the pointer updates
         before you write them.
SIGNALS: "linked list", "ListNode", "head", "reverse", "merge",
         "remove the nth node from the end"

SKELETON (all 4 walk like this):
    ListNode curr = head;
    while (curr != null) {
        // use curr
        curr = curr.next;
    }

CORE CODE:
    206 Reverse: bookmark, turn, move prev, move curr
        ListNode prev = null, curr = head, next = null;
        while (curr != null) {
            next = curr.next;
            curr.next = prev;
            prev = curr;
            curr = next;
        }
        return prev;

    21 Merge Two Sorted Lists: connect the smaller node, then move its pointer
        ListNode head = null, tail = null;
        while (l1 != null || l2 != null) {
            ListNode take = (l2 == null || (l1 != null && l1.val <= l2.val)) ? l1 : l2;
            if (take == l1) l1 = l1.next; else l2 = l2.next;
            if (head == null) { head = take; tail = take; }
            else { tail.next = take; tail = take; }
        }

    2 Add Two Numbers: one digit at a time, with a carry
        ListNode head = null, tail = null; int carry = 0;
        while (l1 != null || l2 != null || carry != 0) {
            int sum = carry;
            if (l1 != null) { sum += l1.val; l1 = l1.next; }
            if (l2 != null) { sum += l2.val; l2 = l2.next; }
            ListNode node = new ListNode(sum % 10);
            carry = sum / 10;
            if (head == null) { head = node; tail = node; }
            else { tail.next = node; tail = node; }
        }

    19 Remove Nth From End: a dummy node, and a gap of n + 1
        ListNode dummy = new ListNode(0); dummy.next = head;
        ListNode slow = dummy, fast = dummy; int gap = 0;
        while (fast != null) {
            fast = fast.next; gap++;
            if (gap > n + 1) { slow = slow.next; gap--; }
        }
        slow.next = slow.next.next;
        return dummy.next;

TRAPS:
    - 206: save curr.next before you change it.
    - 2: the loop must also run when only the carry is left: [5] + [5] = [0, 1].
    - 19: without a dummy node, removing the head is a special case.
    - 21: exactly one list moves in each step.

IMPROVEMENTS:
    - 2, 21: a dummy node removes the head == null branch.
    - 206: the recursive version (the follow-up).
```

## Template J: backtracking

Family: [backtracking](backtracking/).

```text
Template J = backtracking (17, 22)

PATTERN: Make each partial result one step longer, for all choices.
         Keep a result only if it can still become valid.
SIGNALS: "all combinations", "all possible", "generate all",
         "letter combinations", "well-formed parentheses"

HOW MANY ROUNDS: the outer loop count is the length of one finished
         result. Each round adds one character to each result.

SKELETON (17 and 22 share this):
    List<String> results = new ArrayList<>(List.of(""));
    for (int step = 0; step < STEPS; step++) {     // STEPS = the length of one result
        List<String> next = new ArrayList<>();
        for (String item : results)
            for (char c : CHOICES)
                if (STILL VALID) next.add(item + c);
        results = next;
    }
    return results;

WHAT CHANGES:
    17  STEPS = digits.length(): one letter for each digit.
        CHOICES = the letters of digit [step]. Always valid.
        First line: if (digits.isEmpty()) return new ArrayList<>();
    22  STEPS = 2 * n: n "(" and n ")". CHOICES = "()".
        Balance: ( = +1, ) = -1. Valid: 0 <= balance <= 2n - length.

TRAPS:
    - 17: an empty input gives [], not [""]. With 0 rounds, the skeleton
      returns its start value [""], so check for empty input first.
    - 22: check both limits: balance >= 0 (no ")" before its "("), and
      balance <= the characters left.
    - item + c makes a new String each time.

IMPROVEMENTS:
    - Real backtracking: one StringBuilder. Append, call again, then
      deleteCharAt. In 22, send the counts of ( and ) as parameters.
```

## Template K: stack basics

Family: [stack](stack/) (20, 155).

```text
Template K = stack basics (20, 155)

PATTERN: Last in, first out. The newest open item must close first.
         An item can keep extra data for its level.
SIGNALS: "valid brackets", "matching", "getMin in O(1)", "push / pop / top"

CORE CODE:
    20 Valid Parentheses: push the openers; a closer must match the top
        Deque<Character> stack = new ArrayDeque<>();
        Map<Character, Character> pairs = Map.of(')', '(', ']', '[', '}', '{');  // closer -> opener
        if (s.length() % 2 != 0) return false;
        for (char c : s.toCharArray()) {
            if (!pairs.containsKey(c)) stack.push(c);                   // an opener
            else if (stack.isEmpty() || stack.peek() != pairs.get(c)) return false;
            else stack.pop();
        }
        return stack.isEmpty();

    155 Min Stack: each row keeps [value, the minimum at its level]
        start:       topPosition = 0; minVal = Integer.MAX_VALUE;
        push(value): minVal = Math.min(minVal, value);
                     store [value, minVal] at topPosition; topPosition++;
        pop():       topPosition--;
                     minVal = (topPosition == 0) ? Integer.MAX_VALUE : row(topPosition - 1)[1];
        top():       row(topPosition - 1)[0]
        getMin():    minVal

TRAPS:
    - 20: a closer with an empty stack gives false.
    - 20: Character != Character compares objects. It works for brackets,
      because Java keeps one object for each small character. Use char,
      or .equals().
    - 155: topPosition is the number of items. The top is at topPosition - 1.
    - 155: after a pop, the minimum comes from the new top row. No search.
```

## Template L: keep the answer so far

Families: [arrays-and-strings](arrays-and-strings/) (14), [running-count](running-count/) (2672).

```text
Template L = keep the answer so far (14, 2672)

PATTERN: Keep one value for the whole input (the prefix, the count).
         Change it a little at each step. Do not calculate it again
         from the start.
SIGNALS: "longest common prefix", "after each query", "adjacent pairs"

CORE CODE:
    14 Longest Common Prefix: make the prefix shorter until each string starts with it
        String prefix = strs[0];
        for (int i = 1; i < strs.length; i++)
            while (!strs[i].startsWith(prefix))
                prefix = prefix.substring(0, prefix.length() - 1);
        return prefix;

    2672 Same Color Pairs: take away the old pairs, paint, then add the new pairs
        // before the loop: int[] colors = new int[n], answer = new int[queries.length]; int pairs = 0;
        // for each query q: int pos = queries[q][0], color = queries[q][1];
        if (color == colors[pos]) { answer[q] = pairs; continue; }
        if (colors[pos] != 0) {                                   // old pairs
            if (pos > 0 && colors[pos - 1] == colors[pos]) pairs--;
            if (pos < n - 1 && colors[pos + 1] == colors[pos]) pairs--;
        }
        colors[pos] = color;                                      // paint
        if (pos > 0 && colors[pos - 1] == color) pairs++;         // new pairs
        if (pos < n - 1 && colors[pos + 1] == color) pairs++;
        answer[q] = pairs;

TRAPS:
    - 14: the while loop always stops, because each string starts with "".
    - 2672: the same color again changes nothing: skip it.
    - 2672: an unpainted position (0) has no pairs. Check that each neighbor
      is inside the array: pos > 0, pos < n - 1.

IMPROVEMENTS:
    - 14: the vertical version: compare one column at a time, and stop at
      the first difference.
```

## Tricks to remember

A template cannot give these. Each one is a fact or a formula to remember, because it is slow to work out during a problem. If you remember only 3, take 1, 2 and 4: they come back the most in new problems.

1. **Zigzag (6):** the rows repeat every `2 × numRows − 2` characters. On the way down, the row is `step`. On the way up, it is `cycle − step`.
2. **Circular array (503):** walk `2n` times and read `nums[i % n]`.
3. **Count as an index (347):** a count is between 1 and n, so it can be the index of a bucket. You do not need to sort.
4. **The "nothing" value (303, 560, 238):** start with 0 for a sum, 1 for a product, and `{0: 1}` in a map.
5. **Minimum at each level (155):** each item keeps the minimum at its level, so a pop needs no search.
6. **Gap of n + 1 (19):** with a dummy node, keep the two pointers `n + 1` apart. The slow pointer stops right before the node to remove.
7. **Two centers (5):** a palindrome has its center on a letter `(i, i)` or between two letters `(i, i + 1)`.
8. **Roman numbers (13):** subtract a symbol that is smaller than the next one. IX = −1 + 10.
9. **Overflow check (7, 8):** before `result * 10 + digit`, check `result > (MAX − digit) / 10`.
10. **Only the neighbors change (2672):** a query changes only the pairs with its two neighbors, so do not count again from the start.
11. **Cooldown formula (621):** `max(tasks.length, (most − 1) × (n + 1) + ties)`.
12. **Possible or not (767):** a letter can have a maximum of `(length + 1) / 2` copies.
13. **How many rounds (17, 22):** the outer loop count is the length of one finished result: `digits.length()` in 17, `2n` in 22.
14. **Same remainder (523):** two balances with the same remainder `% k` differ by a multiple of k. Thus, the numbers between them add up to a multiple of k.
15. **Occurrence or position (560, 523):** before you write a map of balances, decide what its value means: how many times (to count subarrays, start `{0: 1}`), or the first index (to check a length, start `{0: -1}`).
