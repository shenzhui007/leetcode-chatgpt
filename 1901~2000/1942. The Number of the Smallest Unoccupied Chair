from heapq import heappop, heappush
from typing import List

class Solution:
    def smallestChair(self, times: List[List[int]], targetFriend: int) -> int:
        events = sorted((arrive,leave,i) for i,(arrive,leave) in enumerate(times))
        occupied = []
        available = []
        next_chair = 0
        for arrive,leave,i in events:
            while occupied and occupied[0][0] <= arrive:
                _,chair = heappop(occupied)
                heappush(available,chair)
            if available:
                chair = heappop(available)
            else:
                chair = next_chair
                next_chair += 1
            if i == targetFriend:
                return chair
            heappush(occupied,(leave,chair))
