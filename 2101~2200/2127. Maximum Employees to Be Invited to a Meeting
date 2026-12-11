from collections import deque
from typing import List

class Solution:
    def maximumInvitations(self, favorite: List[int]) -> int:
        size = len(favorite)
        indegree = [0] * size
        for person in favorite:
            indegree[person] += 1

        depth = [1] * size
        queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
        while queue:
            person = queue.popleft()
            target = favorite[person]
            depth[target] = max(depth[target], depth[person] + 1)
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)

        longest_cycle = pair_total = 0
        for start in range(size):
            if indegree[start] == 0:
                continue
            length = 0
            person = start
            while indegree[person]:
                indegree[person] = 0
                length += 1
                person = favorite[person]
            if length == 2:
                pair_total += depth[start] + depth[favorite[start]]
            else:
                longest_cycle = max(longest_cycle, length)
        return max(longest_cycle, pair_total)
