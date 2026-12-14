from typing import List


class Solution:
    def maxPathLength(self, coordinates: List[List[int]], k: int) -> int:
        from bisect import bisect_left
        a, b = coordinates[k]
        tails = []
        for x, y in sorted(coordinates, key=lambda p: (p[0], -p[1])):
            if (x - a) * (y - b) <= 0:
                continue
            i = bisect_left(tails, y)
            if i == len(tails):
                tails.append(y)
            else:
                tails[i] = y
        return 1 + len(tails)
