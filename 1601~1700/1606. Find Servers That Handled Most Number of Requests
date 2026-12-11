from heapq import heappop, heappush
from typing import List

class Solution:
    def busiestServers(self, k: int, arrival: List[int], load: List[int]) -> List[int]:
        available = list(range(k))
        busy = []
        count = [0] * k
        for index, (time, duration) in enumerate(zip(arrival, load)):
            while busy and busy[0][0] <= time:
                _, server = heappop(busy)
                heappush(available, index + (server - index) % k)
            if available:
                server = heappop(available) % k
                count[server] += 1
                heappush(busy, (time + duration, server))
        most = max(count)
        return [server for server, tasks in enumerate(count) if tasks == most]
