from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def findCrossingTime(self, n: int, k: int, time: List[List[int]]) -> int:
        priority = [(-(go + back), -i) for i, (go, _, back, _) in enumerate(time)]
        left_wait = priority.copy()
        heapify(left_wait)
        right_wait = []
        left_busy, right_busy = [], []
        now = 0

        while n or right_wait or right_busy:
            for busy, waiting in ((left_busy, left_wait), (right_busy, right_wait)):
                while busy and busy[0][0] <= now:
                    _, worker = heappop(busy)
                    heappush(waiting, priority[worker])

            if right_wait:
                _, negative_worker = heappop(right_wait)
                worker = -negative_worker
                now += time[worker][2]
                heappush(left_busy, (now + time[worker][3], worker))
            elif n and left_wait:
                _, negative_worker = heappop(left_wait)
                worker = -negative_worker
                now += time[worker][0]
                heappush(right_busy, (now + time[worker][1], worker))
                n -= 1
            else:
                ready = [busy[0][0] for busy in (left_busy, right_busy) if busy]
                now = min(ready)

        return now
