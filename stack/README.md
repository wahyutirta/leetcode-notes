# Stack

## Tips

**Use a stack when the newest open item must close first.**

- Push each opening bracket.
- For a closing bracket, the top of the stack must be the opening bracket of the same type. If the stack is empty or the top is incorrect, return `false`.
- At the end, the stack must be empty.
- A string with an odd length is never valid (20).

## General solution

A stack gives back the item that you added last: last in, first out. Use a stack when the newest open item must close first. Also use a stack when you must compare each item with the items before it.

In Java, use `ArrayDeque` (`push`, `pop`, `peek`). In Python, use a `list` (`append`, `pop`, `stack[-1]`).

**Brackets** (20):
- Opening bracket: push it.
- Closing bracket: the top of the stack must be the opening bracket of the same type. Pop it. If the stack is empty or the top is incorrect, the string is not valid.
- At the end, the stack must be empty. If opening brackets remain, the string is not valid.

Fast exit: a string with an odd length is never valid.

Other problems with a stack: 155 Min Stack, 150 Evaluate Reverse Polish Notation, 739 Daily Temperatures (monotonic stack).

---

## 20. Valid Parentheses (Easy) — `0020-valid-parentheses.java` · `0020-valid-parentheses.py`

**Takeaway:** Push each opening bracket. Each closing bracket must match the top of the stack.

https://leetcode.com/problems/valid-parentheses/

**Method:** Push each opening bracket. For a closing bracket, the top of the stack must be its opening pair: pop it. The keys of the map are the **closing** brackets, and the input contains only brackets. Thus, `!pairs.containsKey(c)` means that `c` is an opening bracket.

**Visualization:** The stack after each character. The top of the stack is on the right.

```text
s = "{[]}"                                  s = "([)]"
c   action                 stack            c   action                    stack
{   opening: push          {                (   opening: push             (
[   opening: push          { [              [   opening: push             ( [
]   top [ is the pair: pop {                )   top [ is not (: false     ( [
}   top { is the pair: pop (empty)
end: stack is empty: true
```

**Complexity:** O(n) time, O(n) space.

**Errors that I made:**
- `==` and `!=` on `String` values compare **objects**, not text. Use `.equals()`, or use `char`.
- If the map is `Map<String, String>` and you search with a `char`, the search never finds a key. The key types must be the same.
- For a closing bracket and an **empty** stack, return `false` immediately (`")"`, `"))"`). I changed `empty || wrong` into `!empty && wrong`, and then `"))"` was valid.
- If opening brackets remain at the end (`"(("`), the string is not valid.

**Improvements:**
- Use `stack.peek()`, not `stack.get(stack.size() - 1)`.
- `stack.peek() != pairs.get(c)` compares two `Character` **objects**. It works only because Java uses the same cached objects again for small characters. A safer method is `char top = stack.peek();`, then compare.
- Use `ArrayDeque`, not the old `Stack` class. Or use a `char[]` with a `top` index. This method uses only primitives and is the fastest.
- A method without a map: for `(`, push `)`. For `[`, push `]`. For `{`, push `}`. For a closing bracket, pop and compare the result with `c`.
- The `else if` and `else` branches check conditions that the earlier branches already checked. Change them into one condition: if `stack.isEmpty() || top != expected`, return `false`.
