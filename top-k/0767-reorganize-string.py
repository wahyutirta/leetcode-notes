# 767. Reorganize String (Medium)
# https://leetcode.com/problems/reorganize-string/
#
# Problem (in my words):
#   I get a string s. I put its letters in a new order, so that no two
#   neighbors are the same letter. I return one such string, or "" if no
#   such order exists.
#   Example: "aab" -> "aba"
#   Example: "aaab" -> ""
#   Limits: 1 <= s.length <= 500
#           s has only lowercase English letters
#
# Keywords -> what to loop:
#   "no two neighbors are the same"  -> a cooldown of 1: a letter placed at position i is
#                                       ready at i + 2. It is 621 with n = 1.
#   "any order"                      -> place the letter with the most left first: a max-heap of
#                                       [letter, count left].
#   "or return \"\""                 -> not possible if no letter is ready for the next
#                                       position. Fast test: most copies > (length + 1) / 2.

# 767. Reorganize String: Python version of 0767-reorganize-string.java (same approach)
import heapq
from collections import deque


class Solution:
    def reorganizeString(self, s: str) -> str:
        string_counter = [0] * 26
        char_result = [""] * len(s)
        for c in s:
            string_counter[ord(c) - ord("a")] += 1

        # a max-heap of (-count left, letter). Python has only a min-heap, so store -count.
        heap = [(-cnt, chr(ord("a") + k)) for k, cnt in enumerate(string_counter) if cnt > 0]
        heapq.heapify(heap)

        # 621 with n = 1: a letter placed at position i waits until position i + 2.
        # Each waiting item: (letter, count left, ready position).
        char_waiting_queue = deque()

        i = 0
        while True:
            while char_waiting_queue and char_waiting_queue[0][2] <= i:
                letter, left, _ = char_waiting_queue.popleft()
                heapq.heappush(heap, (-left, letter))

            neg_count, letter = heapq.heappop(heap)
            char_result[i] = letter
            left_to_place = -neg_count - 1
            if left_to_place > 0:
                char_waiting_queue.append((letter, left_to_place, i + 1 + 1))

            i += 1

            if not heap and not char_waiting_queue:
                break
            # no letter is ready for the next position: the string is not possible
            if not heap and char_waiting_queue[0][2] > i:
                break

        result = "".join(c for c in char_result if c)
        if len(result) != len(s):
            return ""
        return result


if __name__ == "__main__":
    def valid(src, out):
        return sorted(src) == sorted(out) and all(out[k] != out[k - 1] for k in range(1, len(out)))

    s = Solution()
    # LeetCode examples
    assert s.reorganizeString("aab") == "aba"
    assert s.reorganizeString("aaab") == ""
    # one letter
    assert s.reorganizeString("a") == "a"
    # more tests: any correct order is accepted
    for src in ["vvvlo", "aaabbc", "abab", "zzzyyx"]:
        assert valid(src, s.reorganizeString(src)), src
    # impossible: one letter has more than (length + 1) / 2 copies
    assert s.reorganizeString("aaaabb") == ""
    print("767 Reorganize String: all tests passed")
