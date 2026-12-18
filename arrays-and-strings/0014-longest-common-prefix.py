# 14. Longest Common Prefix (Easy)
# https://leetcode.com/problems/longest-common-prefix/
#
# Problem (in my words):
#   I get an array of strings. I return the longest start that all strings
#   share. If there is none, I return "".
#   Example: ["flower","flow","flight"] -> "fl"
#   Example: ["dog","racecar","car"] -> ""
#   Limits: 1 <= strs.length <= 200
#           0 <= strs[i].length <= 200
#           lowercase letters
#
# Keywords -> what to loop:
#   "common prefix"  -> the first string is the first prefix. I check each
#                       string after the first one, and I make the prefix shorter
#                       until the string starts with it.

# 14. Longest Common Prefix: Python version of 0014-longest-common-prefix.java (same approach)
from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        l_prefix = ""

        for i in range(len(strs)):
            is_match = False
            while not is_match:
                current_string = strs[i]

                if i == 0:
                    l_prefix = current_string
                    is_match = True
                else:
                    # every string starts with "": the loop stops before the prefix gets shorter than ""
                    if current_string.startswith(l_prefix):
                        is_match = True
                    else:
                        l_prefix = l_prefix[0:len(l_prefix) - 1]
        return l_prefix


if __name__ == "__main__":
    s = Solution()
    assert s.longestCommonPrefix(["flower", "flow", "flight"]) == "fl"
    assert s.longestCommonPrefix(["dog", "racecar", "car"]) == ""
    assert s.longestCommonPrefix(["a"]) == "a"
    assert s.longestCommonPrefix([""]) == ""
    assert s.longestCommonPrefix(["", "b"]) == ""
    assert s.longestCommonPrefix(["ab", "a"]) == "a"
    assert s.longestCommonPrefix(["abc", "abc"]) == "abc"
    assert s.longestCommonPrefix(["c", "acc", "ccc"]) == ""
    print("14 Longest Common Prefix: all tests passed")
