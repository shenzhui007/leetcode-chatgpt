from typing import List


class Solution:
    def minRectanglesToCoverPoints(self, points: List[List[int]], w: int) -> int:
        count = 0
        right = -1
        for x in sorted(x for x, _ in points):
            if x > right:
                count += 1
                right = x + w
        return count
