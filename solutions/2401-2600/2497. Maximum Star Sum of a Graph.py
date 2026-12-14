from typing import List

class Solution:
    def maxStarSum(self, vals: List[int], edges: List[List[int]], k: int) -> int:
        neighbors = [[] for _ in vals]
        for a, b in edges:
            if vals[b] > 0:
                neighbors[a].append(vals[b])
            if vals[a] > 0:
                neighbors[b].append(vals[a])
        answer = max(vals)
        for value, adjacent in zip(vals, neighbors):
            adjacent.sort(reverse=True)
            answer = max(answer, value + sum(adjacent[:k]))
        return answer
