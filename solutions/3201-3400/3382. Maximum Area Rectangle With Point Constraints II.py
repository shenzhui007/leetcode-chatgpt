from typing import List


class Solution:
    def maxRectangleArea(self, xCoord: List[int], yCoord: List[int]) -> int:
        n = len(yCoord)
        rank = {y: i for i, y in enumerate(sorted(set(yCoord)), 1)}
        bit = [0] * (n+1)

        def count(i):
            total = 0
            while i:
                total += bit[i]
                i -= i & -i
            return total

        last = {}
        best = px = -1
        for x, y in sorted(zip(xCoord, yCoord)):
            i = rank[y]
            while i <= n:
                bit[i] += 1
                i += i & -i
            if px == x:
                pair = py, y
                size = count(rank[y]) - count(rank[py]-1)
                if pair in last:
                    left, old = last[pair]
                    if size == old + 2:
                        best = max(best, (y-py)*(x-left))
                last[pair] = x, size
            px, py = x, y
        return best
