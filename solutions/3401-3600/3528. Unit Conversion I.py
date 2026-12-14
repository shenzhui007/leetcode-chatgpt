from typing import List


class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(len(conversions)+1)]
        for a, b, w in conversions:
            graph[a].append((b, w))
        ans = [1]*len(graph)
        stack = [0]
        while stack:
            u = stack.pop()
            for v, w in graph[u]:
                ans[v] = ans[u]*w % 1000000007
                stack.append(v)
        return ans
