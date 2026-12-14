from typing import List


class Solution:
    def nearestDrone(self, drones: List[List[int]], target: List[int]) -> int:
        best, ans = float("inf"), -1
        for i, (x, y, limit) in enumerate(drones):
            d = abs(x - target[0]) + abs(y - target[1])
            if d <= limit and d < best:
                best, ans = d, i
        return ans
