from typing import List


class Solution:
    def maxLen(self, n: int, edges: List[List[int]], label: str) -> int:
        g = [[] for _ in label]
        stack = [(i, i, 1 << i) for i in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
            if label[u] == label[v]:
                stack.append((u, v, (1 << u) | (1 << v)))
        seen = set()
        ans = 1
        while stack:
            u, v, mask = stack.pop()
            key = min(u, v), max(u, v), mask
            if key in seen:
                continue
            seen.add(key)
            ans = max(ans, mask.bit_count())
            if ans == n:
                break
            for a in g[u]:
                if mask >> a & 1:
                    continue
                used = mask | (1 << a)
                for b in g[v]:
                    if label[a] == label[b] and not (used >> b & 1):
                        stack.append((a, b, used | (1 << b)))
        return ans
