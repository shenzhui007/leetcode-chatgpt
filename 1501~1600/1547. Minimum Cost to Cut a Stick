from typing import List

class Solution:
    def minCost(self, n: int, cuts: List[int]) -> int:
        points = [0] + sorted(cuts) + [n]
        size = len(points)
        costs = [[0] * size for _ in range(size)]
        for width in range(2, size):
            for left in range(size - width):
                right = left + width
                costs[left][right] = points[right] - points[left] + min(
                    costs[left][mid] + costs[mid][right] for mid in range(left + 1, right)
                )
        return costs[0][-1]
