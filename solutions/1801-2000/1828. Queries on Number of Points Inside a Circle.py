from typing import List

class Solution:
    def countPoints(self, points: List[List[int]], queries: List[List[int]]) -> List[int]:
        return [sum((a - x)**2 + (b - y)**2 <= r*r for a, b in points)
                for x, y, r in queries]
