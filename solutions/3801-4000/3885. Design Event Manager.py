from typing import List


class EventManager:
    def __init__(self, events: List[List[int]]):
        from heapq import heapify
        self.active = dict(events)
        self.heap = [(-p, i) for i, p in events]
        heapify(self.heap)

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        from heapq import heappush
        self.active[eventId] = newPriority
        heappush(self.heap, (-newPriority, eventId))

    def pollHighest(self) -> int:
        from heapq import heappop
        while self.heap:
            p, i = heappop(self.heap)
            if self.active.get(i) == -p:
                del self.active[i]
                return i
        return -1
