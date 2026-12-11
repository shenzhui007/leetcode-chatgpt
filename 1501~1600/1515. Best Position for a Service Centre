from math import hypot
from typing import List

class Solution:
    def getMinDistSum(self, positions: List[List[int]]) -> float:
        bottom = min(y for _, y in positions)
        top = max(y for _, y in positions)

        def distance(x, y):
            return sum(hypot(x - px, y - py) for px, py in positions)

        def best_at(x):
            low, high = bottom, top
            for _ in range(52):
                a = (2 * low + high) / 3
                b = (low + 2 * high) / 3
                if distance(x, a) <= distance(x, b):
                    high = b
                else:
                    low = a
            return distance(x, (low + high) / 2)

        left = min(x for x, _ in positions)
        right = max(x for x, _ in positions)
        for _ in range(52):
            a = (2 * left + right) / 3
            b = (left + 2 * right) / 3
            if best_at(a) <= best_at(b):
                right = b
            else:
                left = a
        return best_at((left + right) / 2)
