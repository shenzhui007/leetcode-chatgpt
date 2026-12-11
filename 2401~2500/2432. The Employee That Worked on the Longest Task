from typing import List

class Solution:
    def hardestWorker(self, n: int, logs: List[List[int]]) -> int:
        previous = 0
        best = (0, 0)
        for employee, end in logs:
            best = max(best, (end - previous, -employee))
            previous = end
        return -best[1]
