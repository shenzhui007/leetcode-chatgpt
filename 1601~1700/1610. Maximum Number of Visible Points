from math import atan2, radians, tau
from typing import List

class Solution:
    def visiblePoints(self, points: List[List[int]], angle: int, location: List[int]) -> int:
        here = 0
        angles = []
        x, y = location
        for a, b in points:
            if a == x and b == y:
                here += 1
            else:
                angles.append(atan2(b - y, a - x))
        angles.sort()
        size = len(angles)
        angles += [direction + tau for direction in angles]

        limit = radians(angle) + 1e-12
        right = best = 0
        for left in range(size):
            while right < left + size and angles[right] - angles[left] <= limit:
                right += 1
            best = max(best, right - left)
        return best + here
