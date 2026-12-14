from collections import deque
from typing import List


class Solution:
    def loudAndRich(self, richer: List[List[int]], quiet: List[int]) -> List[int]:
        n = len(quiet)
        poorer = [[] for _ in quiet]
        indegree = [0] * n
        for rich, poor in richer:
            poorer[rich].append(poor)
            indegree[poor] += 1
        answer = list(range(n))
        queue = deque(i for i in range(n) if indegree[i] == 0)
        while queue:
            rich = queue.popleft()
            for poor in poorer[rich]:
                if quiet[answer[rich]] < quiet[answer[poor]]:
                    answer[poor] = answer[rich]
                indegree[poor] -= 1
                if indegree[poor] == 0:
                    queue.append(poor)
        return answer
