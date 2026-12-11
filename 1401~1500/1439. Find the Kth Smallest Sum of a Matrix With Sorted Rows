from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def kthSmallest(self, mat: List[List[int]], k: int) -> int:
        smallest = [0]
        for row in mat:
            heap = [(partial + row[0], i, 0) for i, partial in enumerate(smallest)]
            heapify(heap)
            merged = []
            while heap and len(merged) < k:
                value, i, j = heappop(heap)
                merged.append(value)
                if j + 1 < len(row):
                    heappush(heap, (smallest[i] + row[j + 1], i, j + 1))
            smallest = merged
        return smallest[k - 1]
