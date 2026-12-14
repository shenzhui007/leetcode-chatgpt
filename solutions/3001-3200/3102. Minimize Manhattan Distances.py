from typing import List


class Solution:
    def minimumDistance(self, points: List[List[int]]) -> int:
        def diameter(skip):
            best = (-1, -1, -1)
            for sign in (1, -1):
                low, high = float("inf"), float("-inf")
                for i, (x, y) in enumerate(points):
                    if i == skip:
                        continue
                    value = x + sign * y
                    if value <= low:
                        low, left = value, i
                    if value > high:
                        high, right = value, i
                if high - low > best[0]:
                    best = (high - low, left, right)
            return best

        # A deletion outside a farthest pair leaves its distance unchanged.
        _, a, b = diameter(None)
        return min(diameter(a)[0], diameter(b)[0])
