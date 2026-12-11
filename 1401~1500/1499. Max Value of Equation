from collections import deque
from typing import List

class Solution:
    def findMaxValueOfEquation(self, points: List[List[int]], k: int) -> int:
        eligible = deque()
        best = float('-inf')
        for x, y in points:
            while eligible and x - eligible[0][0] > k:
                eligible.popleft()
            if eligible:
                best = max(best, x + y + eligible[0][1])
            score = y - x
            while eligible and eligible[-1][1] <= score:
                eligible.pop()
            eligible.append((x, score))
        return best
