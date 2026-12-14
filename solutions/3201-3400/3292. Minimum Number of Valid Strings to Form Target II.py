from typing import List


class Solution:
    def minValidStrings(self, words: List[str], target: str) -> int:
        from collections import deque
        edges = [{}]
        depth = [0]
        for word in words:
            u = 0
            for c in word:
                if c not in edges[u]:
                    edges[u][c] = len(edges)
                    edges.append({})
                    depth.append(depth[u] + 1)
                u = edges[u][c]
        fail = [0] * len(edges)
        queue = deque(edges[0].values())
        while queue:
            u = queue.popleft()
            for c, v in edges[u].items():
                p = fail[u]
                while p and c not in edges[p]:
                    p = fail[p]
                fail[v] = edges[p].get(c, 0)
                queue.append(v)

        dp = [0]
        u = 0
        for c in target:
            while u and c not in edges[u]:
                u = fail[u]
            u = edges[u].get(c, 0)
            if not u:
                return -1
            dp.append(1 + dp[-depth[u]])
        return dp[-1]
