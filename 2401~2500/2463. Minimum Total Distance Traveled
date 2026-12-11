from math import inf
from typing import List

class Solution:
    def minimumTotalDistance(self, robot: List[int], factory: List[List[int]]) -> int:
        robots = sorted(robot)
        dp = [0] + [inf] * len(robots)
        for position, capacity in sorted(factory):
            for count in range(len(robots), 0, -1):
                distance = 0
                for size in range(1, min(capacity, count) + 1):
                    distance += abs(robots[count - size] - position)
                    dp[count] = min(dp[count], dp[count - size] + distance)
        return dp[-1]
