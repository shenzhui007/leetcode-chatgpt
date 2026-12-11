from typing import List

class Solution:
    def minSideJumps(self, obstacles: List[int]) -> int:
        cost = [1, 0, 1]
        for obstacle in obstacles[1:]:
            if obstacle:
                cost[obstacle - 1] = float('inf')
            best = min(cost)
            for lane in range(3):
                if lane + 1 != obstacle:
                    cost[lane] = min(cost[lane], best + 1)
        return min(cost)
