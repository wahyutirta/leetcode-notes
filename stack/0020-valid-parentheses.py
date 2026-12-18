# 20. Valid Parentheses (Easy)
# https://leetcode.com/problems/valid-parentheses/
#
# Problem (in my words):
#   I get a string of brackets: ( ) [ ] { }. I return true if each closing
#   bracket closes the newest open bracket of the same type, and no bracket
#   stays open.
#   Example: "()" -> true
#   Example: "()[]{}" -> true
#   Example: "(]" -> false
#   Example: "([])" -> true
#   Example: "([)]" -> false
#   Limits: 1 <= s.length <= 10^4
#           only the characters ()[]{}
#
# Keywords -> what to loop:
#   "brackets"             -> I read each character one time.
#   "newest open bracket"  -> a stack: push each open bracket, pop when it closes.

# 20. Valid Parentheses: Python version of 0020-valid-parentheses.java (same approach)


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            "}": "{",
            ")": "(",
            "]": "[",
        }

        if len(s) % 2 != 0:
            return False

        for i in range(len(s)):
            c = s[i]

            # if not closing
            if c not in pairs:
                stack.append(c)
            # closing without pairs
            elif c in pairs and len(stack) == 0:
                return False
            else:
                if len(stack) != 0 and stack[len(stack) - 1] != pairs[c]:
                    return False
                else:
                    stack.pop()
        return len(stack) == 0


if __name__ == "__main__":
    s = Solution()
    assert s.isValid("()") is True
    assert s.isValid("()[]{}") is True
    assert s.isValid("(]") is False
    assert s.isValid("([])") is True
    assert s.isValid("([)]") is False
    # closing bracket with an empty stack
    assert s.isValid(")") is False
    assert s.isValid("))") is False
    # opening brackets left at the end
    assert s.isValid("((") is False
    print("20 Valid Parentheses: all tests passed")
