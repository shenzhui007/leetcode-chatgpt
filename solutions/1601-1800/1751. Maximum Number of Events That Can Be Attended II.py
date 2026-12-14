from bisect import bisect_right
from typing import List

class Solution:
    def maxValue(self, events: List[List[int]], k: int) -> int:
        events = sorted(events)
        starts = [event[0] for event in events]
        successors = [bisect_right(starts, end) for _, end, _ in events]
        n = len(events)
        previous = [0] * (n + 1)
        for _ in range(k):
            current = [0] * (n + 1)
            for i in range(n - 1, -1, -1):
                current[i] = max(current[i + 1], events[i][2] + previous[successors[i]])
            if current[0] == previous[0]:
                break
            previous = current
        return previous[0]
