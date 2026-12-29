# 402. Remove K Digits (Medium)
# https://leetcode.com/problems/remove-k-digits/
#
# Problem (in my words):
#   num is a number as a string. I remove exactly k digits, and the other digits
#   keep their order. I return the smallest number that is left, as a string,
#   without zeros at the start. If no digit is left, I return "0".
#   Example: num = "1432219", k = 3 -> "1219"
#   Example: num = "10200", k = 1 -> "200"
#   Example: num = "10", k = 2 -> "0"
#   Limits: 1 <= k <= num.length <= 10^5
#           num has only digits
#           num has no zeros at the start, except the number 0 itself
#
# Keywords -> what to loop:
#   "remove k digits"         -> each digit one time. A pop is a removal: a maximum of k pops.
#   "the smallest number"     -> a bigger digit before a smaller digit must go. The stack goes
#                                up from the bottom to the top (a monotonic stack).
#   k can be left             -> after the loop, pop the k that is left from the top.
#   "return a string",        -> the answer can have 10^5 digits. Never parse it into an int.
#   10^5 digits                  Skip the zeros at the start as characters. Empty -> "0".

# 402. Remove K Digits: Python version of 0402-remove-k-digits.java (same approach)
from itertools import combinations


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        # a Python list is the stack: append, [-1] and pop all work on the right (the top)
        d = []
        counter = 0
        for c in num:
            while d:
                prev_c = d[-1]
                if counter < k and prev_c > c:
                    d.pop()
                    counter = counter + 1
                else:
                    break
            d.append(c)

        # the digits only went up at the end: remove the k that is left from the top
        while counter < k:
            d.pop()
            counter = counter + 1

        # a Python list reads from the bottom to the top. Skip the zeros at the start.
        sb = []
        for c in d:
            if not sb and c != "0":
                sb.append(c)
            elif sb:
                sb.append(c)
        if not sb:
            return "0"
        return "".join(sb)


def brute_force(num: str, k: int) -> str:
    # try each set of digits to keep (only for short inputs)
    best = None
    for keep in combinations(range(len(num)), len(num) - k):
        s = "".join(num[i] for i in keep).lstrip("0") or "0"
        if best is None or (len(s), s) < (len(best), best):
            best = s
    return best


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.removeKdigits("1432219", 3) == "1219"
    assert s.removeKdigits("10200", 1) == "200"
    assert s.removeKdigits("10", 2) == "0"
    # k is left after the loop: the digits only go up
    assert s.removeKdigits("12345", 2) == "123"
    assert s.removeKdigits("12", 1) == "1"
    # equal digits: pop only when the top is bigger
    assert s.removeKdigits("11", 1) == "1"
    assert s.removeKdigits("112", 1) == "11"
    # only zeros are left: the stack is not empty, but the answer is
    assert s.removeKdigits("100", 1) == "0"
    assert s.removeKdigits("10001", 4) == "0"
    # a long answer: never turn it into a number
    long_num = "1" + "0" * 5000 + "1"
    assert s.removeKdigits(long_num, 1) == "1"
    # compare with the brute force on all short numbers of a few shapes
    for num in ["9", "10", "1432219", "10200", "9876", "1234", "1001", "3021", "112233", "543212"]:
        for k in range(1, len(num) + 1):
            assert s.removeKdigits(num, k) == brute_force(num, k), (num, k)
    print("402 Remove K Digits: all tests passed")
