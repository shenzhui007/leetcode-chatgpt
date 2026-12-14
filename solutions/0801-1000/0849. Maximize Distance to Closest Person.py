from typing import List


class Solution:
    def maxDistToClosest(self, seats: List[int]) -> int:
        previous = -1
        best = 0
        for i, occupied in enumerate(seats):
            if occupied:
                best = max(best, i if previous == -1 else (i - previous) // 2)
                previous = i
        return max(best, len(seats) - 1 - previous)
