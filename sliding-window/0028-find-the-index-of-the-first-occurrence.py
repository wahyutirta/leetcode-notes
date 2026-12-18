# 28. Find the Index of the First Occurrence in a String (Easy)
# https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
#
# Problem (in my words):
#   I get two strings, haystack and needle. I return the first index where
#   needle starts in haystack, or -1.
#   Example: "sadbutsad", "sad" -> 0
#   Example: "leetcode", "leeto" -> -1
#   Limits: 1 <= haystack.length, needle.length <= 10^4
#           lowercase letters
#
# Keywords -> what to loop:
#   "first occurrence"  -> I try each start where the needle fits: n - m + 1
#                          starts. I stop at the first match.

# 28. Find the Index of the First Occurrence in a String: Python version of 0028-find-the-index-of-the-first-occurrence.java (same approach)


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        needle_len = len(needle)
        haystack_len = len(haystack)
        for i in range(haystack_len - needle_len + 1):
            # a while loop, not "for j in range(...)": after a full match,
            # j must be needle_len (as in the Java for loop), not needle_len - 1
            j = 0
            while j < needle_len:
                cn = needle[j]
                ch = haystack[i + j]

                if cn != ch:
                    break
                j += 1
            if j == needle_len:
                return i
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.strStr("sadbutsad", "sad") == 0
    assert s.strStr("leetcode", "leeto") == -1
    assert s.strStr("a", "a") == 0
    assert s.strStr("abc", "c") == 2
    assert s.strStr("mississippi", "issip") == 4
    # needle longer than haystack
    assert s.strStr("aaa", "aaaa") == -1
    print("28 Find the Index of the First Occurrence in a String: all tests passed")
