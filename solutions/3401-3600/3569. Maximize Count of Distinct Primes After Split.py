from typing import List


class Solution:
    def maximumCount(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        from collections import defaultdict
        from heapq import heappush, heappop
        from math import isqrt
        limit = max(max(nums), max(v for _, v in queries))
        prime = [False, False] + [True]*(limit-1)
        for i in range(2, isqrt(limit)+1):
            if prime[i]:
                for j in range(i*i, limit+1, i):
                    prime[j] = False
        n = len(nums)
        size = 1 << n.bit_length()
        tree = [0]*(2*size)
        low, high = defaultdict(list), defaultdict(list)
        active = 0

        lazy = [0]*(2*size)

        def update(l, r, d, node=1, a=0, b=size):
            if l <= a and b <= r:
                lazy[node] += d
                tree[node] += d
                return
            mid = (a+b)//2
            if l < mid:
                update(l, r, d, node*2, a, mid)
            if r > mid:
                update(l, r, d, node*2+1, mid, b)
            tree[node] = lazy[node] + max(tree[node*2], tree[node*2+1])

        def apply(x, d):
            nonlocal active
            lo, hi = low[x], high[x]
            while lo and nums[lo[0]] != x:
                heappop(lo)
            while hi and nums[-hi[0]] != x:
                heappop(hi)
            if lo:
                active += d
                if lo[0] < -hi[0]:
                    update(lo[0], -hi[0], d)

        for i, x in enumerate(nums):
            if prime[x]:
                heappush(low[x], i)
                heappush(high[x], -i)
        for x in low:
            apply(x, 1)
        ans = []
        for i, x in queries:
            y = nums[i]
            if x != y:
                if prime[y]:
                    apply(y, -1)
                if prime[x]:
                    apply(x, -1)
                    heappush(low[x], i)
                    heappush(high[x], -i)
                nums[i] = x
                if prime[y]:
                    apply(y, 1)
                if prime[x]:
                    apply(x, 1)
            ans.append(active + tree[1])
        return ans
