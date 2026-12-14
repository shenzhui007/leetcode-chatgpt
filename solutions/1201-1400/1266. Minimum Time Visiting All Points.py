from typing import List


class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
        return sum(max(abs(x-u),abs(y-v)) for (x,y),(u,v) in zip(points,points[1:]))
