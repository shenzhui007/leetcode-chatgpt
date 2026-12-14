from typing import List


class Solution:
    def sortArray(self, nums: List[int], pre: List[int], cost: List[int]) -> int:
        from heapq import heappop, heappush
        start = bytes(nums)
        goal = bytes(range(len(nums)))
        dist = {start: 0}
        heap = [(0, start)]
        moves = list(zip(pre, cost))
        while heap:
            d, a = heappop(heap)
            if a == goal:
                return d
            if d != dist[a]:
                continue
            for k, price in moves:
                b = a[k - 1::-1] + a[k:]
                if d + price < dist.get(b, 10**18):
                    dist[b] = d + price
                    heappush(heap, (d + price, b))
        return -1
