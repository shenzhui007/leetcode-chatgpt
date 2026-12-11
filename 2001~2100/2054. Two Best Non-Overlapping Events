from typing import List
from bisect import bisect_right

class Solution:
    def maxTwoEvents(self, events: List[List[int]]) -> int:
        events.sort()
        n = len(events)
        starts = [e[0] for e in events]
        best = [0]*(n+1)
        for i in range(n-1,-1,-1):
            best[i] = max(best[i+1],events[i][2])
        return max(value+best[bisect_right(starts,end)] for _,end,value in events)
