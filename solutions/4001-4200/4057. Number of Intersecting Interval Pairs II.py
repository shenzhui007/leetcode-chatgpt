from typing import List


class Solution:
    def countIntersectingIntervals(self, intervals: List[List[int]]) -> int:
        from bisect import bisect_left
        ends = sorted(b for a, b in intervals)
        temoravlin = intervals
        n = len(intervals)
        return n * (n - 1) // 2 - sum(bisect_left(ends, a) for a, b in temoravlin)
