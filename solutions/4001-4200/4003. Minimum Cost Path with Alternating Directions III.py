from typing import List


class Solution:
    def minCost(self, m: int, n: int, penalty: List[List[int]]) -> int:
        from heapq import heappop, heappush
        q = [(1, 0, 0, 0)]
        seen = set()
        while q:
            cost, i, j, p = heappop(q)
            if (i, j, p) in seen:
                continue
            if i == m-1 and j == n-1:
                return cost
            seen.add((i, j, p))
            fee = penalty[i][j]
            heappush(q, (cost+fee, i, j, 1-p))
            for x, y in ((i+1,j), (i,j+1), (i-1,j), (i,j-1)):
                if 0 <= x < m and 0 <= y < n:
                    extra = fee if (x+y < i+j) != p else 0
                    heappush(q, (cost+(x+1)*(y+1)+extra, x, y, 1-p))
