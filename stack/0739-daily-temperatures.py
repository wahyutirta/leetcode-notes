# 739. Daily Temperatures (Medium)
# https://leetcode.com/problems/daily-temperatures/
#
# Problem (in my words):
#   I get the temperature of each day. For each day, I return the number of
#   days until a warmer day. If no warmer day comes, I return 0.
#   Example: [73,74,75,71,69,72,76,73] -> [1,1,4,2,1,1,0,0]
#   Example: [30,40,50,60] -> [1,1,1,0]
#   Example: [30,60,90] -> [1,1,0]
#   Limits: 1 <= temperatures.length <= 10^5
#           30 <= temperatures[i] <= 100
#
# Keywords -> what to loop:
#   "each day"    -> I look at each day one time: n steps.
#   "warmer day"  -> a stack of the days that still wait. A while loop pops
#                    until the top is not colder.

# 739. Daily Temperatures: Python version of 0739-daily-temperatures.java (same approach)
from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)
        # the indices of the days that still wait for a warmer day
        stack = []

        for i in range(len(temperatures)):
            # day i answers each colder day on top of the stack
            while stack and temperatures[stack[-1]] < temperatures[i]:
                day = stack.pop()
                answer[day] = i - day
            # day i also waits for a warmer day
            stack.append(i)
        return answer


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert s.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert s.dailyTemperatures([30, 60, 90]) == [1, 1, 0]
    # one warmer day answers many days
    assert s.dailyTemperatures([73, 71, 69, 72]) == [0, 2, 1, 0]
    # colder each day: no answer
    assert s.dailyTemperatures([90, 80, 70]) == [0, 0, 0]
    # an equal temperature is not warmer
    assert s.dailyTemperatures([50, 50, 50]) == [0, 0, 0]
    assert s.dailyTemperatures([50, 50, 60]) == [2, 1, 0]
    # one day
    assert s.dailyTemperatures([55]) == [0]
    print("739 Daily Temperatures: all tests passed")
