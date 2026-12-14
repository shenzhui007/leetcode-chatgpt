from typing import List


class Solution:
    def minIncrements(self, n: int, cost: List[int]) -> int:
        paths = cost.copy()
        increments = 0
        for i in range(n // 2 - 1, -1, -1):
            left, right = paths[2 * i + 1], paths[2 * i + 2]
            increments += abs(left - right)
            paths[i] += max(left, right)
        return increments
