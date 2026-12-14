from typing import List


class Router:
    def __init__(self, memoryLimit: int):
        from collections import defaultdict, deque
        self.cap = memoryLimit
        self.q = deque()
        self.seen = set()
        self.times = defaultdict(list)
        self.start = defaultdict(int)

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        packet = (source, destination, timestamp)
        if packet in self.seen:
            return False
        if len(self.q) == self.cap:
            self.forwardPacket()
        self.q.append(packet)
        self.seen.add(packet)
        self.times[destination].append(timestamp)
        return True

    def forwardPacket(self) -> List[int]:
        if not self.q:
            return []
        packet = self.q.popleft()
        self.seen.remove(packet)
        self.start[packet[1]] += 1
        return list(packet)

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        from bisect import bisect_left, bisect_right
        times = self.times[destination]
        lo = self.start[destination]
        return bisect_right(times, endTime, lo) - bisect_left(times, startTime, lo)
