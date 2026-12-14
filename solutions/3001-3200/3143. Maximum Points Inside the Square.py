from typing import List


class Solution:
    def maxPointsInsideSquare(self, points: List[List[int]], s: str) -> int:
        nearest = {}
        limit = float("inf")
        for (x, y), tag in zip(points, s):
            radius = max(abs(x), abs(y))
            prior = nearest.get(tag, float("inf"))
            # The larger radius is the first that includes both points.
            limit = min(limit, max(prior, radius))
            nearest[tag] = min(prior, radius)
        return sum(radius < limit for radius in nearest.values())
