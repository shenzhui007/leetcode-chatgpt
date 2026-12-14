from heapq import heappush, heapreplace
from typing import List

class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        ends = []
        for start, end in sorted(intervals):
            if ends and ends[0] < start:
                heapreplace(ends, end)
            else:
                heappush(ends, end)
        return len(ends)
