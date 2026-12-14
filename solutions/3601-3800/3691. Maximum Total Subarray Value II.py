from typing import List


class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        from heapq import heapify, heappop, heappush
        n = len(nums)
        low, high = [nums], [nums]
        h = 1
        while h*2 <= n:
            a, b = low[-1], high[-1]
            low.append(list(map(min, a, a[h:])))
            high.append(list(map(max, b, b[h:])))
            h *= 2

        def entry(i, j):
            t = (j-i).bit_length()-1
            a, b = low[t], high[t]
            r = j-(1 << t)
            return min(a[i], a[r])-max(b[i], b[r]), i, j

        heap = [entry(i, n) for i in range(n)]
        heapify(heap)
        ans = 0
        for _ in range(k):
            v, i, j = heappop(heap)
            ans -= v
            if j > i+1:
                heappush(heap, entry(i, j-1))
        return ans
