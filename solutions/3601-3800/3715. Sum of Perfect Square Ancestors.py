from typing import List


class Solution:
    def sumOfAncestors(self, n: int, edges: List[List[int]], nums: List[int]) -> int:
        from collections import Counter
        from math import isqrt
        m = max(nums)
        kernel = list(range(m+1))
        for i in range(2, isqrt(m)+1):
            square = i*i
            for j in range(square, m+1, square):
                kernel[j] = kernel[j//square]
        g = [[] for _ in nums]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        stack = [(0, -1)]
        freq = Counter()
        ans = 0
        while stack:
            u, p = stack.pop()
            if u < 0:
                freq[kernel[nums[~u]]] -= 1
                continue
            x = kernel[nums[u]]
            ans += freq[x]
            freq[x] += 1
            stack.append((~u, p))
            stack.extend((v, u) for v in g[u] if v != p)
        return ans
