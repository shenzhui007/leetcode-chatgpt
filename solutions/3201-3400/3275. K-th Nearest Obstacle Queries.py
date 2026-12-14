from typing import List


class Solution:
    def resultsArray(self, queries: List[List[int]], k: int) -> List[int]:
        from heapq import heappush, heappushpop
        heap = []
        result = []
        for x, y in queries:
            d = -abs(x) - abs(y)
            if len(heap) < k:
                heappush(heap, d)
            else:
                heappushpop(heap, d)
            result.append(-heap[0] if len(heap) == k else -1)
        return result
