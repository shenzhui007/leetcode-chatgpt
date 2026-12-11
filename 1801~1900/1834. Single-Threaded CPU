from heapq import heappop, heappush
from typing import List

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        jobs = sorted((arrival, duration, i) for i, (arrival, duration) in enumerate(tasks))
        ready = []
        result = []
        i = time = 0
        while i < len(jobs) or ready:
            if not ready:
                time = max(time, jobs[i][0])
            while i < len(jobs) and jobs[i][0] <= time:
                _, duration, index = jobs[i]
                heappush(ready, (duration, index))
                i += 1
            duration, index = heappop(ready)
            time += duration
            result.append(index)
        return result
