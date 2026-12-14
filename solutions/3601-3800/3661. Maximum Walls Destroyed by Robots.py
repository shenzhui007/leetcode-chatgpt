from typing import List


class Solution:
    def maxWalls(self, robots: List[int], distance: List[int], walls: List[int]) -> int:
        from bisect import bisect_left, bisect_right
        a = sorted(zip(robots, distance))
        w = sorted(walls)

        def count(l, r):
            return max(0, bisect_right(w, r)-bisect_left(w, l))

        left = right = prev = end = 0
        for i, (x, d) in enumerate(a):
            lo = max(prev+1, x-d)
            hi = min(a[i+1][0]-1, x+d) if i+1 < len(a) else x+d
            l = max(left+count(lo, x), right+count(max(lo, end+1), x))
            right = max(left, right)+count(x, hi)
            left = l
            prev, end = x, hi
        return max(left, right)
