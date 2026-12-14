from typing import List


class Solution:
    def minimumThreshold(self, n: int, edges: List[List[int]], source: int, target: int, k: int) -> int:
        from collections import deque
        from bisect import bisect_left
        adj = [[] for _ in range(n)]
        weights = {0}
        for a, b, w in edges:
            adj[a].append((b, w))
            adj[b].append((a, w))
            weights.add(w)

        def possible(t):
            dist = [k+1]*n
            dist[source] = 0
            q = deque([source])
            while q:
                i = q.popleft()
                if i == target:
                    return True
                for j, w in adj[i]:
                    d = dist[i]+(w > t)
                    if d < dist[j]:
                        dist[j] = d
                        (q.append if w > t else q.appendleft)(j)
            return False

        vals = sorted(weights)
        i = bisect_left(vals, True, key=possible)
        return vals[i] if i < len(vals) else -1
