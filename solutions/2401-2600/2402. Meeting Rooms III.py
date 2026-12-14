from heapq import heappop, heappush
from typing import List

class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        available = list(range(n))
        occupied = []
        bookings = [0] * n
        for start, end in sorted(meetings):
            while occupied and occupied[0][0] <= start:
                _, room = heappop(occupied)
                heappush(available, room)
            if available:
                room = heappop(available)
            else:
                free_at, room = heappop(occupied)
                end += free_at - start
            heappush(occupied, (end, room))
            bookings[room] += 1
        return max(range(n), key=bookings.__getitem__)
