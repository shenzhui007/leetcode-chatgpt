from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def maxAverageRatio(self, classes: List[List[int]], extraStudents: int) -> float:
        def key(passed, total):
            return -(total - passed) / (total * (total + 1))

        heap = [(key(p, t), p, t) for p, t in classes]
        heapify(heap)
        for _ in range(extraStudents):
            _, p, t = heappop(heap)
            p, t = p + 1, t + 1
            heappush(heap, (key(p, t), p, t))
        return sum(p / t for _, p, t in heap) / len(classes)
