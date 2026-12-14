from typing import List


class Solution:
    def maxScore(self, n: int, edges: List[List[int]]) -> int:
        ans = n*(n-1) + sum(i*(i+2) for i in range(1, n-1))
        return ans + 2*(len(edges) == n)
