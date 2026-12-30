# Syntax: Java and Python

This page has three parts:
1. The Java syntax that I use most in my solutions, and the same syntax in Python.
2. The Java syntax that I used incorrectly and that caused compile errors, with the correct Java and the Python equivalent.
3. A checklist of Python errors.

The numbers in the tables are the problems that use the syntax. The column "Python trap" tells the error that Python gives, or the incorrect result that Python gives without an error.

**The most important difference:** Java finds a compile error before the code runs. Python finds most errors only when it runs the line. A typo such as `lenght(x)` in a branch that your test does not run gives no error. Thus, in Python, make tests that run each branch.

## 1. The syntax that I use most

### Loops and conditions

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `while (i < n) { ... }` | `while i < n:` | 2, 3, 5, 7, 9, 11, 14, 15, 16, 18, 19, 21, 26, 27, 206 | Put a `:` at the end of the line, and indent the body. As in Java, `continue` in a `while` loop does not increase the counter. |
| `for (int i = 0; i < n; i++)` | `for i in range(n):` | 1, 4, 5, 6, 8, 13, 14, 15, 16, 18, 20, 22, 28 | `range(a, b)` does not include `b`. After the loop, `i` is `n - 1`, not `n` (28). A change to `i` in the body does not change the next value of `i`. |
| `for (String w : list)` | `for w in words:` | 17, 22, 49, 242 | — |
| `for (char c : s.toCharArray())` | `for c in s:` | 17, 22, 242 | In Python, a `for` loop works directly on a string. |
| `i++`, `i--` | `i += 1`, `i -= 1` | most | `i++` is a `SyntaxError`. |
| `&&`, `\|\|`, `!` | `and`, `or`, `not` | most | `&&` is a `SyntaxError`. |
| `true`, `false`, `null` | `True`, `False`, `None` | 1, 4, 8, 9, 14, 20, 242 | Write them with a capital letter. Examine `None` with `is None`. |
| `cond ? a : b` | `a if cond else b` | 4, 5, 6, 8 | The condition is in the middle. |
| `break;`, `continue;` | `break`, `continue` | 1, 8, 9, 28 / 15, 16, 18 | — |

### Strings and characters

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `s.length()`, `arr.length` | `len(s)`, `len(arr)` | 3, 5, 6, 8, 13, 14, 20, 22, 28 / 1, 4, 11, 14, 15, 16, 18, 26, 27, 35 | `s.length()` is an `AttributeError`. |
| `s.charAt(i)` | `s[i]` | 3, 5, 6, 8, 13, 20, 28 | `s[i]` is a string with one letter. Python has no `char` type. `s[i] = "x"` is a `TypeError`: a string cannot change. |
| `s.substring(a, b)` | `s[a:b]` | 5, 14 | The slice does not include `b`, the same as in Java. |
| `s.toCharArray()` | `list(s)` | 17, 22, 49, 242 | You usually do not need it: loop on `s` directly. |
| `String.valueOf(x)` | `str(x)` | 3, 7, 13 | — |
| `new String(chars)`, `String.join("", parts)` | `"".join(parts)` | 6, 49 / 3 | `join` is a method of the separator. All items must be strings: `"".join([1, 2])` is a `TypeError`. |
| `s.equals(t)`, `s.isEmpty()` | `s == t`, `not s` | 17, 20, 242 | In Python, `==` compares the values. Use `is` only for `None`. |
| `s.startsWith(p)` | `s.startswith(p)` | 14 | The `w` is lowercase. `startsWith` is an `AttributeError`. |
| `s.strip()` | `s.strip()` | 8 | — |
| `c - 'a'`, `c - '0'` | `ord(c) - ord("a")`, `int(c)` | 242 / 8 | `"c" - "a"` is a `TypeError`. To change a code to a character, use `chr(n)`. |
| `"a"` (String), `'a'` (char) | `"a"` or `'a'` | all | In Python, the two forms are the same: a string. |

### Arrays and lists

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `new int[n]` | `[0] * n` | 1, 242 | For a list of lists, use `[[] for _ in range(n)]`. `[[]] * n` puts **one** shared list in all slots, the same as `Arrays.fill(arr, new StringBuilder())`. |
| `new ArrayList<>()`, `list.add(x)` | `[]`, `lst.append(x)` | 3, 15, 17, 18, 22, 49 | `lst.add(x)` is an `AttributeError` (`add` is for a `set`). `append` returns `None`, not the list. |
| `list.set(i, x)` | `lst[i] = x` | 155 | The two only change an item that exists. For `i == size`, Java throws `IndexOutOfBoundsException`, and Python gives `IndexError`. Use `add` or `append`. |
| `List.of(a, b)` | `[a, b]` | 18, 49 | A Python list can always change. |
| `Arrays.sort(nums)` | `nums.sort()` or `sorted(nums)` | 15, 16, 18, 49 | `nums.sort()` returns `None`. Thus, `x = nums.sort()` makes `x` `None`. `sorted(s)` on a string gives a list: use `"".join(sorted(s))`. |
| `Arrays.sort(cars, (a, b) -> Double.compare(b[0], a[0]))` | `cars.sort(key=lambda car: car[0], reverse=True)` | 853 | `key` gives the value to sort by. `reverse=True` sorts from the largest to the smallest. |
| `Arrays.toString(count)` | `str(count)`, or `tuple(count)` as a key | 242 | A `list` cannot be a `dict` key (`TypeError: unhashable`). Use `tuple(count)`. |
| `Arrays.copyOfRange(nums, a, b)` | `nums[a:b]` | 35 | The slice also makes a copy. |
| `Arrays.fill(result, -1)` | `result = [-1] * n` | 503 | `[-1] * n` is correct for numbers. For a list of lists, use `[[] for _ in range(n)]`. |
| `int[] prefix = new int[n + 1];`, then `prefix[i + 1] = prefix[i] + nums[i];` | `list(itertools.accumulate(nums, initial=0))` | 303 | `initial=0` puts the extra 0 slot at the start. |
| `nums[i]` after the end | `nums[i]` after the end | — | `IndexError`. But `nums[-1]` gives the **last** item, without an error. |

### Maps

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `new HashMap<>()`, `Map.of(k, v, ...)` | `{}`, `{k: v, ...}` | 17, 22, 49 / 13, 20, 22 | `{}` is an empty `dict`. `{x}` is a `set`, not a list. |
| `map.get(k)` | `d.get(k)` or `d[k]` | 13, 17, 20, 22, 49 | `d[k]` for a key that is not there is a `KeyError`. `d.get(k)` returns `None`. `d.get(k, 0)` replaces `getOrDefault`. |
| `map.getOrDefault(k, -1)` | `d.get(k, -1)` | 496 | Without a default, `d.get(k)` returns `None` for a missing key. |
| `map.computeIfAbsent(k, x -> new ArrayDeque<>()).add(v)` | `d.setdefault(k, deque()).append(v)` | 973 | It makes the list only if the key is not there, then it adds the item. |
| `map.put(k, v)` | `d[k] = v` | 17, 49 | — |
| `map.containsKey(k)` | `k in d` | 20 | — |
| `map.values()` | `list(d.values())` | 49 | `d.values()` is a view. To return a list, use `list(...)`. |

### Numbers

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `x / 10`, `x % 10` (int) | `x // 10`, `x % 10` | 2, 7, 9, 12 | `/` always gives a float. With negative numbers, `//` and `%` round to minus infinity: `-7 // 2 == -4` and `-7 % 10 == 3`. In Java, `-7 / 2 == -3` and `-7 % 10 == -7`. For digits of a negative number, use `abs(x)` first. |
| `(double) (a + b) / 2` | `(a + b) / 2` | 4 | `4 / 2` is `2.0`, a float. |
| `(double) (target - p) / speed` | `(target - p) / speed` | 853 | `/` always gives a float. In Java, `(target - p) / speed` with two `int` values removes the fraction before Java stores a `double`. |
| `(int) x` | `int(x)` | 8, 242 | `int(-3.5)` is `-3`: toward zero, as in Java. `int("42abc")` is a `ValueError`. `int(" 42 ")` is `42`. |
| `long`, `(long) a + b` | no cast | 7, 8, 18 | Python `int` values never overflow. Thus, Python does not tell you when a value is outside the `int` range. For 7 and 8, compare with `2**31 - 1` and `-2**31` yourself. |
| `Integer.MAX_VALUE` | `2**31 - 1`, or `float("inf")` for a "best" value | 8 | — |
| `Long.parseLong(s)`, `Integer.parseInt(s)` | `int(s)` | 7 | `int(s)` never overflows. |
| `Integer.parseInt(s)` on a long digit string | `int(s)` | 402 | Python 3.11 and newer refuses more than 4300 digits by default (`ValueError`). Do not turn a long digit string into a number. To remove the zeros at the start, use `s.lstrip("0") or "0"`. |
| `Math.abs`, `Math.max`, `Math.min` | `abs`, `max`, `min` | 11, 16 | Do not use `max`, `min`, `sum`, `len`, `list` or `str` as variable names. Then the function is not available. |

### Linked lists and stack

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `while (node != null)` | `while node is not None:` | 2, 19, 21, 206 | `node.next` on `None` is an `AttributeError` (Java: `NullPointerException`). |
| `ListNode dummy = new ListNode(0);` | `dummy = ListNode(0)` | 19 | No `new`. |
| `stack.push(c)`, `stack.pop()`, `stack.peek()` | `stack.append(c)`, `stack.pop()`, `stack[-1]` | 20, 503, 739 | `pop()` on an empty list is an `IndexError`. Examine `if not stack` first. |
| `while (!s.isEmpty() && t[s.peek()] < t[i])` | `while stack and t[stack[-1]] < t[i]:` | 503, 739 | `stack[-1]` on an empty list is an `IndexError`. Put `stack and` first. |
| `Deque<int[]> ad = new ArrayDeque<>();`, `ad.push(new int[] {p, c});` | `stack.append((p, c))` | 901 | A tuple is a good pair in Python: `p, c = stack[-1]`. |
| a queue: `q.offer(x)`, `q.poll()`, `q.peek()` | `collections.deque`: `q.append(x)`, `q.popleft()`, `q[0]` | 621 | `push` and `pop` make a stack, not a queue. |
| `ArrayDeque`: `push`, `peek`, `pop` on the left; `add` on the right | `stack.append(c)`, `stack[-1]`, `stack.pop()`, all on the right | 402 | A Python list has one end for a stack: the right. There is no `add` or `push` trap. |
| `d.descendingIterator()` (an `ArrayDeque` from the bottom to the top) | `for c in stack:` | 402 | A Python list reads from the bottom to the top. `"".join(stack)` gives the digits in order. |

### Heap

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `new PriorityQueue<>((a, b) -> Integer.compare(c.get(a), c.get(b)))` | `heap = []`, then `heapq.heappush(heap, (c[x], x))` | 347 | `heapq` has no comparator. Push a tuple: Python compares the first item first. |
| `heap.add(x)`, `heap.poll()`, `heap.peek()`, `heap.size()` | `heapq.heappush(heap, x)`, `heapq.heappop(heap)`, `heap[0]`, `len(heap)` | 347, 703 | `heapq.heappop` on an empty list is an `IndexError`. In Java, `poll()` returns `null`. |
| `heap.isEmpty()` | `not heap` | 703 | `PriorityQueue` has no `empty()`. Only `Stack` has `empty()`. |
| `heap.poll(); heap.add(x);` | `heapq.heapreplace(heap, x)` | 703 | `heapreplace` removes first, then pushes. `heappushpop` pushes first, then removes. |
| `new PriorityQueue<>(Collections.reverseOrder())` | `heapq.heappush(h, -x)`, then `-heapq.heappop(h)` | 1046 | Python has only a min-heap. For a max-heap, store `-x`, and read `-h[0]`. |
| `new PriorityQueue<int[]>((a, b) -> Integer.compare(a[0]*a[0] + a[1]*a[1], b[0]*b[0] + b[1]*b[1]))` | `heapq.heappush(h, (x*x + y*y, x, y))` | 973 | In Python, a tuple compares by its first value first. Put the key first. |
| a max-heap: `Integer.compare(c.get(b), c.get(a))` | push `(-c[x], x)` | 347 | Python 3.14 also has `heappush_max` and `heappop_max`. An older Python does not have them. |
| `new ArrayList<>()` for each bucket | `[[] for _ in range(n + 1)]` | 347 | `[[]] * (n + 1)` puts one shared list in all buckets. |

### Classes and methods

| Java | Python | Problems | Python trap |
|---|---|---|---|
| `helper(x)` in the same class | `self.helper(x)` | all with a helper | Without `self.`, Python gives `NameError` when it runs the line. |
| a field: `Map<...> charValue = ...;` | `self.char_value` or a class attribute | 13, 22 | Without `self.`, the method cannot find the field. |
| a constructor: `MinStack() { minVal = Integer.MAX_VALUE; }` | `def __init__(self): self.min_val = 2**31 - 1` | 155 | Without `self.`, Python makes a local variable, as `int minVal = ...` does in a Java constructor. Then the field does not exist, and the next method gives `AttributeError`. |
| `return x;` | `return x` | all | A missing `return` is not an error in Python. The method returns `None`. |
| `System.out.printf("%d%n", x)` | `print(f"{x}")` | — | — |

## 2. Compile errors that I made, and the Python equivalent

| Problem | What I wrote | Correct Java | Python | Python error to avoid |
|---|---|---|---|---|
| 1 | `var int[] result` | `int[] result` or `var result = ...` | `result = [0, 0]` | Python has no type in the declaration. |
| 3 | `String(c)` | `String.valueOf(c)` | `str(c)` | — |
| 3 | `s.lenght()` | `s.length()` | `len(s)` | A typo is found only when the line runs. |
| 3 | `HashMap<Object, Object>`, then `int x = map.get(k)` | `HashMap<Character, Integer>` | `d = {}` | — |
| 3 | `while (true)` without `break`, then `return` | add the `break` | `while True:` and `break` | No error. The code after the loop never runs. |
| 6 | `[]String rows` | `String[] rows` | `rows = [""] * n` | — |
| 6 | `rows[r].append(c)` on a `String` | `rows[r] += c`, or a `StringBuilder` | `rows[r] += c` | A Python string has no `append`: `AttributeError`. |
| 6 | `rows.join()` | `String.join("", rows)` | `"".join(rows)` | `rows.join("")` is an `AttributeError`. |
| 6 | `s.split()` with no argument | `s.split("")`, or `charAt(i)` | `list(s)` | In Python, `s.split()` splits at spaces. It does not split into characters. |
| 7 | `int final = ...` | another name: `result` | `result = ...` | Python keywords also cannot be names: `def`, `class`, `in`, `is`, `not`, `pass`, `lambda`. |
| 7 | `int x = someLong;` | `int x = (int) someLong;` | no cast | — |
| 8 | `return int (result * sign);` | `return (int) (result * sign);` | `return int(result * sign)` | In Python, `int(...)` is a function call. |
| 8 | `(int) result * sign` | `(int) (result * sign)` | no cast | — |
| 8 | the helper called with one argument, but it has two | the two arguments | `self.helper(a, b)` | `TypeError: missing 1 required positional argument`, but only when the line runs. |
| 13 | `map.add(...)` in the class body | `Map.of(...)` as a field | `character_map = {...}` in the class | — |
| 13 | a comma after the last argument of `Map.of(...)` | no comma | `{"I": 1, "V": 5,}` is correct | `x = 1,` makes a tuple `(1,)`, not the number 1. |
| 17 | `new List<>()` | `new ArrayList<>()` | `[]` | — |
| 17 | `Map<char, String>` | `Map<Character, String>` | `{"2": "abc"}` | — |
| 17, 22 | `for (char c : s)` | `for (char c : s.toCharArray())` | `for c in s:` | — |
| 17 | a `char[]` used as a `List<Character>` | `toCharArray()`, then a loop | `list(s)` | — |
| 17 | `Map.of` with more than 10 pairs | `new HashMap<>()` and `put` | `{...}` | No limit in Python. |
| 2 | `System.out.println("%d", x)` | `System.out.printf("%d%n", x)` | `print(f"{x}")` | — |
| 2 | no `return` in a method that returns `ListNode` | `return head;` | `return head` | No error. The method returns `None`. |
| 22 | a method inside another method | each method directly in the class | `def` in the class | Python permits a `def` inside a `def`, but it is not a method of the class. |
| 22 | a method used a local variable of another method | a field or a parameter | `self.x` or a parameter | `NameError` when the line runs. |
| 22 | `Map<Characters, int>` without a name | `Map<Character, Integer> charValue` | `char_value = {...}` | — |
| 28 | `j` declared in the inner `for`, then used after the loop | declare `j` before the loop | `j = 0` and a `while` loop | After `for j in range(n)`, `j` is `n - 1` (28). |
| 49 | `new ArrayList<>({inputS})` | `new ArrayList<>(List.of(inputS))` | `[input_s]` | `{input_s}` is a `set`, not a list. |
| 242 | `chars[i] = chars[i] + 1` on a `char[]` | `chars[i]++` | `count[i] += 1` on a list of `int` | — |
| 347 | `new PriorityQueue<>((a, b) -> ...;)` | `new PriorityQueue<>((a, b) -> ...);` | `heap = []` | — |
| 347 | `heap.size` | `heap.size()` | `len(heap)` | — |
| 347 | `heap.pool()` | `heap.poll()` | `heapq.heappop(heap)` | A wrong name is an `AttributeError`, but only when the line runs. |
| 347 | `return heap.toArray();` for an `int[]` | an `int[]`, filled with `poll()` in a loop | a list, filled with `heapq.heappop` in a loop | — |
| 347 | `for (int i; i < n; i++)` | `for (int i = 0; i < n; i++)` | `for i in range(n):` | — |
| 347 | `int count = map.get(i);`, then `count == null` | `Integer count = map.get(i);` | `count = d.get(i)`, then `if count is None:` | — |
| 560 | `List<...> keyRow = mapSum.get(keyRow);` | `mapSum.get(key)` | `key_row = map_sum.get(key)` | Python finds the wrong name only when the line runs (`NameError`). |
| 560 | `if (val)` with an `Integer` | `if (val != null)` | `if val is not None:` | `if val:` is also false for `0`. |
| 560 | `mapSum.put(key, )` | `mapSum.put(key, mapSum.getOrDefault(key, 0) + 1)` | `d[key] = d.get(key, 0) + 1` | — |
| 560 | `mapSum.put(key, row.add(x))` | `row.add(x);`, then `mapSum.put(key, row);` | `row.append(x)`, then `d[key] = row` | `append` returns `None`. |
| 503 | a `}` missing after the `while` body | close each block with `}` | the indentation ends the block | Python has no braces. A wrong indentation puts a line in the wrong block, without an error. |
| 853 | `Deque<double[]> s = new ArrayDeque<>()` without `;` | `new ArrayDeque<>();` | `s = []` | Python needs no `;` at the end of a line. |

## 3. Python checklist

Before you run or submit the Python version, examine these items:

1. `:` at the end of each `if`, `for`, `while`, `def` and `class` line. The body is indented.
2. `self.` before each helper method and each field.
3. `True`, `False`, `None` with a capital letter. `and`, `or`, `not`, not `&&`, `||`, `!`.
4. `i += 1`, not `i++`.
5. `//` for integer division. Be careful with `//` and `%` on negative numbers.
6. No overflow: for 7 and 8, compare with `2**31 - 1` and `-2**31` yourself.
7. `d.get(k)` or `k in d` before `d[k]`.
8. `nums.sort()` returns `None`. `lst.append(x)` returns `None`.
9. A list of lists: `[[] for _ in range(n)]`, not `[[]] * n`.
10. A `dict` key cannot be a `list`. Use a `str` or a `tuple`.
11. Each method returns a value on each path. A missing `return` gives `None`, not an error.
12. Run tests that use each branch. Python finds a typo or a wrong argument count only when it runs the line.
13. `heapq` is a min-heap, and it has no comparator. Push a tuple `(count, num)`. For a max-heap, push `(-count, num)`.
14. `if val:` is false for `None` and also for `0`. To test for a missing key, use `if val is not None:`.
