from typing import List


class Solution:
    def shortestDistanceAfterQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        incoming = [[] for _ in range(n)]
        dist = list(range(n))
        answer = []
        for a, b in queries:
            incoming[b].append(a)
            for i in range(b, n):
                dist[i] = min(dist[i], dist[i - 1] + 1)
                for j in incoming[i]:
                    dist[i] = min(dist[i], dist[j] + 1)
            answer.append(dist[-1])
        return answer
