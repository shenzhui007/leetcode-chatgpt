class Solution:
    def minOperations(self, n: int, m: int) -> int:
        from heapq import heappop, heappush
        limit = 10 ** len(str(n))
        prime = [False, False] + [True] * (limit-2)
        for p in range(2, limit):
            if prime[p]:
                for j in range(p*p, limit, p):
                    prime[j] = False
        heap = [(n, n)]
        while heap:
            cost, x = heappop(heap)
            if prime[x]:
                continue
            if x == m:
                return cost
            prime[x] = True
            unit = 1
            while unit < limit:
                d = x // unit % 10
                if d < 9:
                    heappush(heap, (cost+x+unit, x+unit))
                if d > (unit == limit//10):
                    heappush(heap, (cost+x-unit, x-unit))
                unit *= 10
        return -1
