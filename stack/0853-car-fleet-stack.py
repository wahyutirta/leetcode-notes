# 853. Car Fleet (Medium)
# https://leetcode.com/problems/car-fleet/
#
# Problem (in my words):
#   n cars drive on one road to the same target. Each car has a start position
#   and a speed. A car cannot pass the car in front of it. When it catches up,
#   it drives at the speed of that car. Cars that drive together are one fleet.
#   A car that catches up exactly at the target is also in that fleet. I return
#   the number of fleets that arrive at the target.
#   Example: target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3] -> 3
#   Example: target = 10, position = [3], speed = [3] -> 1
#   Example: target = 100, position = [0,2,4], speed = [4,2,1] -> 1
#   Limits: 1 <= n <= 10^5
#           0 < target <= 10^6
#           0 <= position[i] < target, all values of position are different
#           0 < speed[i] <= 10^6
#
# Keywords -> what to loop:
#   "cannot pass"           -> only the car in front can block a car. Sort by position.
#   "number of fleets"      -> the answer is a count, not indices. Thus, a sort is safe.
#   "arrive at the target"  -> compare the times: (target - position) / speed as a double.
#   from the back           -> the car that blocks a car comes later. A stack keeps the
#                              fleets. A new car pops the cars behind it that catch up.

# 853. Car Fleet: Python version of 0853-car-fleet-stack.java (same approach)
from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # each item: one fleet, kept as the car at its front
        s = []
        cars = []
        for i in range(len(position)):
            cars.append((position[i], (target - position[i]) / speed[i]))
        # furthest to nearest to target [0, 1, 4, 5] where target is 12
        cars.sort(key=lambda car: car[0])

        for curr_car in cars:
            while s:
                prev_car = s[-1]
                if prev_car[1] <= curr_car[1]:
                    # the previous car is further and has a smaller time: it is faster, but the
                    # current car blocks it. Pop it. The current car stands for the fleet.
                    s.pop()
                else:
                    break
            s.append(curr_car)

        return len(s)


if __name__ == "__main__":
    s = Solution()
    # LeetCode examples
    assert s.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert s.carFleet(10, [3], [3]) == 1
    assert s.carFleet(100, [0, 2, 4], [4, 2, 1]) == 1
    # two cars that never meet
    assert s.carFleet(10, [0, 5], [1, 1]) == 2
    # the car behind is faster, and it catches up
    assert s.carFleet(10, [0, 5], [2, 1]) == 1
    # two cars meet exactly at the target: one fleet
    assert s.carFleet(12, [10, 8], [2, 4]) == 1
    # the int division trap in Java: the real times are 2.5 and 2.0, so 2 fleets
    assert s.carFleet(10, [0, 6], [4, 2]) == 2
    # one new car pops two cars behind it: times from the back 4, 2, 5 -> 1 fleet
    assert s.carFleet(20, [15, 10, 0], [1, 5, 5]) == 1
    print("853 Car Fleet (stack): all tests passed")
