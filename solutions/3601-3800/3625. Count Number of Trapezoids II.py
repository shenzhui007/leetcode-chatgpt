from typing import List


class Solution:
    def countTrapezoids(self, points: List[List[int]]) -> int:
        from math import gcd
        from collections import Counter
        slopes, lines, centers, same = (Counter() for _ in range(4))
        ans = 0
        for i, (x, y) in enumerate(points):
            for a, b in points[:i]:
                u, v = x-a, y-b
                g = gcd(u, v)
                if u < 0 or (u == 0 and v < 0):
                    g = -g
                u, v = u//g, v//g
                slope = u, v
                line = slope, u*y-v*x
                mid = x+a, y+b
                key = mid, slope
                ans += slopes[slope]-lines[line]
                ans -= centers[mid]-same[key]
                slopes[slope] += 1
                lines[line] += 1
                centers[mid] += 1
                same[key] += 1
        return ans
