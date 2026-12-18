# 22. Generate Parentheses (Medium)
# https://leetcode.com/problems/generate-parentheses/
#
# Problem (in my words):
#   I get a number n. I return all strings with n "(" and n ")"
#   where each ")" closes an earlier "(".
#   Example: n = 3 -> ["((()))", "(()())", "(())()", "()(())", "()()()"]
#   Example: n = 1 -> ["()"]
#   Limits: 1 <= n <= 8
#
# Keywords -> what to loop:
#   "n pairs"           -> one answer has 2n characters, so I loop 2n rounds.
#   "all combinations"  -> I build all answers together, one character in each round.
#   "well-formed"       -> after each round, I keep a string only if it can still
#                          become valid: the sum is not below 0, and the characters
#                          that remain can close all open "(".

# 22. Generate Parentheses: Python version of 0022-generate-parentheses.java (same approach)
from typing import Dict, List


class Solution:
    char_value: Dict[str, int] = {"(": 1, ")": -1}

    def sum_parenthesis(self, input_s: str, n: int) -> int:
        sum_result = 0
        for c in input_s:
            sum_result = sum_result + self.char_value[c]
        # too many '(': the characters that remain cannot close them all
        if sum_result > 2 * n - len(input_s):
            return -1
        return sum_result

    def generateParenthesis(self, n: int) -> List[str]:
        result_list = []

        result_list.append("")
        # one round per character: each string tries '(' and ')'
        for i in range(n * 2):
            temp_results = []
            for item in result_list:
                for c in "()":
                    temp_string = item + c
                    sum_temp = self.sum_parenthesis(temp_string, n)
                    # keep only strings that can still become valid
                    if sum_temp >= 0:
                        temp_results.append(temp_string)
            result_list = temp_results
        return result_list


if __name__ == "__main__":
    s = Solution()
    assert s.generateParenthesis(1) == ["()"]
    assert sorted(s.generateParenthesis(2)) == ["(())", "()()"]
    assert sorted(s.generateParenthesis(3)) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
    # "()((" never has a sum larger than n = 2, but the characters that remain cannot close it
    assert "()((" not in s.generateParenthesis(2)
    # the number of results for n = 1 ... 8 (the Catalan numbers)
    assert [len(s.generateParenthesis(k)) for k in range(1, 9)] == [1, 2, 5, 14, 42, 132, 429, 1430]
    print("22 Generate Parentheses: all tests passed")
