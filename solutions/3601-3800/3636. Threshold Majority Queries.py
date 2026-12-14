from typing import List


class Solution:
    def subarrayMajority(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        from math import isqrt
        n = len(nums)
        size = max(1, n//isqrt(len(queries)))
        groups = [[] for _ in range(n//size+1)]
        for i, (l, r, k) in enumerate(queries):
            groups[l//size].append((r, l, k, i))
        ans = [-1]*len(queries)
        for b, group in enumerate(groups):
            if not group:
                continue
            start = (b+1)*size
            end = start
            count = {}
            best = val = 0
            for r, l, k, idx in sorted(group):
                while end <= r:
                    x = nums[end]
                    end += 1
                    f = count[x] = count.get(x, 0)+1
                    if f > best or (f == best and x < val):
                        best, val = f, x
                top, mode = best, val
                tail = nums[l:min(start, r+1)]
                for x in tail:
                    f = count[x] = count.get(x, 0)+1
                    if f > top or (f == top and x < mode):
                        top, mode = f, x
                if top >= k:
                    ans[idx] = mode
                for x in tail:
                    count[x] -= 1
        return ans
