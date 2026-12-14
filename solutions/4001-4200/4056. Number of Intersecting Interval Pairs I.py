from typing import List


class Solution:
    def countIntersectingIntervals(self, intervals: List[List[int]]) -> int:
        return sum(a <= d and c <= b for i, (a, b) in enumerate(intervals)
                   for c, d in intervals[:i])
