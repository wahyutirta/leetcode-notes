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
