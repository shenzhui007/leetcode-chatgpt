from math import isqrt
from typing import List

class Solution:
    def countLatticePoints(self, circles: List[List[int]]) -> int:
        points = set()
        for x, y, radius in circles:
            squared = radius * radius
            for dx in range(-radius, radius + 1):
                reach = isqrt(squared - dx * dx)
                points.update((x + dx, y + dy) for dy in range(-reach, reach + 1))
        return len(points)
