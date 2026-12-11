from heapq import heappop, heappush

class SmallestInfiniteSet:
    def __init__(self):
        self.next_number = 1
        self.heap = []
        self.reinserted = set()

    def popSmallest(self) -> int:
        if self.heap:
            value = heappop(self.heap)
            self.reinserted.remove(value)
            return value
        value = self.next_number
        self.next_number += 1
        return value

    def addBack(self, num: int) -> None:
        if num < self.next_number and num not in self.reinserted:
            self.reinserted.add(num)
            heappush(self.heap, num)
