from typing import List


class Solution:
    def maxArea(self, coords: List[List[int]]) -> int:
        ans = 0
        for axis in (0, 1):
            low = min(p[axis] for p in coords)
            high = max(p[axis] for p in coords)
            bounds = {}
            for p in coords:
                x, y = p[axis], p[1-axis]
                a, b = bounds.get(x, (y, y))
                bounds[x] = min(a, y), max(b, y)
            for x, (a, b) in bounds.items():
                ans = max(ans, (b-a)*max(x-low, high-x))
        return ans or -1
