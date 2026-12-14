from typing import List


class Solution:
    def bestTower(self, towers: List[List[int]], center: List[int], radius: int) -> List[int]:
        a, b = center
        best = min(((-q, x, y) for x, y, q in towers if abs(x-a)+abs(y-b) <= radius),
                   default=(0, -1, -1))
        return list(best[1:])
