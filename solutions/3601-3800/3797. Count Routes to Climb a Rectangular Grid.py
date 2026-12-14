from typing import List


class Solution:
    def numberOfRoutes(self, grid: List[str], d: int) -> int:
        from itertools import accumulate
        mod = 1000000007
        m = len(grid[0])

        def spread(a, r, row):
            p = list(accumulate(a, initial=0))
            return [(p[min(m, i+r+1)]-p[max(0, i-r)])%mod if c == "." else 0
                    for i, c in enumerate(row)]

        a = [int(c == ".") for c in grid[-1]]
        for i in range(len(grid)-1, -1, -1):
            if i < len(grid)-1:
                a = spread(a, d-1, grid[i])
            a = spread(a, d, grid[i])
        return sum(a)%mod
