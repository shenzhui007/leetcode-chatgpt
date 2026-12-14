from typing import List


class Solution:
    def minCost(self, n: int, cost: List[List[int]]) -> int:
        dp = {(-1, -1): 0}
        for i in range(n//2):
            dp = {(a, b): cost[i][a] + cost[-1-i][b] +
                  min(v for (x, y), v in dp.items() if x != a and y != b)
                  for a in range(3) for b in range(3) if a != b}
        return min(dp.values())
