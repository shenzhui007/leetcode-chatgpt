from collections import defaultdict
from heapq import heappop, heappush

class NumberContainers:
    def __init__(self):
        self.values = {}
        self.indices = defaultdict(list)

    def change(self, index: int, number: int) -> None:
        if self.values.get(index) != number:
            self.values[index] = number
            heappush(self.indices[number], index)

    def find(self, number: int) -> int:
        heap = self.indices.get(number)
        if not heap:
            return -1
        while heap and self.values[heap[0]] != number:
            heappop(heap)
        return heap[0] if heap else -1
