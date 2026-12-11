from typing import List

class Solution:
    def nearestValidPoint(self, x: int, y: int, points: List[List[int]]) -> int:
        best = float('inf')
        answer = -1
        for i, (px, py) in enumerate(points):
            if px == x or py == y:
                distance = abs(px - x) + abs(py - y)
                if distance < best:
                    best, answer = distance, i
        return answer
