from typing import List

class Solution:
    def minCost(self, houses: List[int], cost: List[List[int]], m: int,
                n: int, target: int) -> int:
        infinity = float('inf')
        previous = {(0, 0): 0}
        for i, painted in enumerate(houses):
            colors = (painted,) if painted else range(1, n + 1)
            current = {}
            for (last, groups), total in previous.items():
                for color in colors:
                    count = groups + (color != last)
                    if count <= target:
                        price = 0 if painted else cost[i][color - 1]
                        key = (color, count)
                        current[key] = min(current.get(key, infinity), total + price)
            previous = current
        best = min((value for (_, groups), value in previous.items()
                    if groups == target), default=infinity)
        return best if best < infinity else -1
