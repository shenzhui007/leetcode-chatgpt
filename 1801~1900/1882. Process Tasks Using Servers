from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        available = [(weight, i) for i, weight in enumerate(servers)]
        heapify(available)
        busy = []
        time = 0
        result = []
        for arrival, duration in enumerate(tasks):
            time = max(time, arrival)
            if not available:
                time = max(time, busy[0][0])
            while busy and busy[0][0] <= time:
                _, weight, server = heappop(busy)
                heappush(available, (weight, server))
            weight, server = heappop(available)
            result.append(server)
            heappush(busy, (time + duration, weight, server))
        return result
