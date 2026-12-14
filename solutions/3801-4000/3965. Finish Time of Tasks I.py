from typing import List


class Solution:
    def finishTime(self, n: int, edges: List[List[int]], baseTime: List[int]) -> int:
        children = [[] for _ in range(n)]
        for a, b in edges:
            children[a].append(b)
        order = [0]
        for u in order:
            order.extend(children[u])
        end = baseTime[:]
        for u in reversed(order):
            if children[u]:
                times = [end[v] for v in children[u]]
                end[u] += 2*max(times)-min(times)
        return end[0]
