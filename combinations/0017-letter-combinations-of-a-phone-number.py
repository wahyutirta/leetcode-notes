# 17. Letter Combinations of a Phone Number: Python version of 0017-letter-combinations-of-a-phone-number.java (same approach)
from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result_list = []
        if not digits:
            return result_list

        digit_strings = []
        phone_dict = {}
        phone_dict["2"] = "abc"
        phone_dict["3"] = "def"
        phone_dict["4"] = "ghi"
        phone_dict["5"] = "jkl"
        phone_dict["6"] = "mno"
        phone_dict["7"] = "pqrs"
        phone_dict["8"] = "tuv"
        phone_dict["9"] = "wxyz"

        for digit in digits:
            digit_strings.append(phone_dict[digit])

        result_list.append("")

        # one round per digit: every string so far gets every letter
        for digit_string in digit_strings:
            temp_result_list = []
            for result_item in result_list:
                for ch in digit_string:
                    temp_result_list.append(result_item + ch)
            result_list = temp_result_list

        return result_list


if __name__ == "__main__":
    s = Solution()
    assert s.letterCombinations("23") == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    assert s.letterCombinations("2") == ["a", "b", "c"]
    # empty input: [], not [""]
    assert s.letterCombinations("") == []
    assert len(s.letterCombinations("79")) == 16
    print("17 Letter Combinations of a Phone Number: all tests passed")
