from typing import List


class Solution:
    def earliestTime(self, tasks: List[List[int]]) -> int:
        return min(s+d for s, d in tasks)
