from typing import List


class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        for a, b in invocations:
            graph[a].append(b)
        bad = {k}
        queue = [k]
        for a in queue:
            for b in graph[a]:
                if b not in bad:
                    bad.add(b)
                    queue.append(b)
        if any(a not in bad and b in bad for a, b in invocations):
            return list(range(n))
        return [i for i in range(n) if i not in bad]
