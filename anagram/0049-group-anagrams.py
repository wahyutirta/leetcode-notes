# 49. Group Anagrams (Medium)
# https://leetcode.com/problems/group-anagrams/
#
# Problem (in my words):
#   I get an array of words. I put the anagrams in groups, and I return the
#   groups in any order. Anagrams have the same letters, the same number of
#   times.
#   Example: ["eat","tea","tan","ate","nat","bat"] -> [["bat"],["nat","tan"],["ate","eat","tea"]]
#   Example: [""] -> [[""]]
#   Example: ["a"] -> [["a"]]
#   Limits: 1 <= strs.length <= 10^4
#           0 <= strs[i].length <= 100
#           lowercase letters
#
# Keywords -> what to loop:
#   "group"    -> I look at each word one time.
#   "anagram"  -> a key (the sorted letters) in a map.

# 49. Group Anagrams: Python version of 0049-group-anagrams.java (same approach)
from typing import Dict, List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map: Dict[str, List[str]] = {}
        for s in strs:
            self.fill_anagram_map(anagram_map, s)
        return list(anagram_map.values())

    # the key: the sorted letters. All anagrams of a word give the same key.
    def get_key_anagram(self, s: str) -> str:
        chars = sorted(s)
        return "".join(chars)

    def fill_anagram_map(self, anagram_map: Dict[str, List[str]], input_s: str) -> None:
        anagram_key = self.get_key_anagram(input_s)

        val = anagram_map.get(anagram_key)
        if val is None:
            val = [input_s]
            anagram_map[anagram_key] = val
        else:
            val.append(input_s)


if __name__ == "__main__":
    s = Solution()

    def same_groups(got, expected):
        return sorted(sorted(g) for g in got) == sorted(sorted(g) for g in expected)

    assert same_groups(s.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]),
                       [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]])
    assert same_groups(s.groupAnagrams([""]), [[""]])
    assert same_groups(s.groupAnagrams(["a"]), [["a"]])
    assert same_groups(s.groupAnagrams(["", ""]), [["", ""]])
    assert same_groups(s.groupAnagrams(["ab", "ba", "abc", "cab", "a"]), [["ab", "ba"], ["abc", "cab"], ["a"]])
    print("49 Group Anagrams: all tests passed")
