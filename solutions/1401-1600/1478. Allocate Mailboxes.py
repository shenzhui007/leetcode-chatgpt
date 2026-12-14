from typing import List

class Solution:
    def minDistance(self, houses: List[int], k: int) -> int:
        houses = sorted(houses)
        size = len(houses)
        distance = [[0] * size for _ in houses]
        for width in range(2, size + 1):
            for start in range(size - width + 1):
                end = start + width - 1
                inner = distance[start + 1][end - 1] if width > 2 else 0
                distance[start][end] = houses[end] - houses[start] + inner

        infinity = float('inf')
        previous = [0] + [infinity] * size
        for used in range(1, k + 1):
            current = [infinity] * (size + 1)
            for end in range(used, size + 1):
                current[end] = min(previous[start] + distance[start][end - 1]
                                   for start in range(used - 1, end))
            previous = current
        return previous[size]
