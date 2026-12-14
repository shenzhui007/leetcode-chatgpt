from typing import List

class Solution:
    def maximalNetworkRank(self, n: int, roads: List[List[int]]) -> int:
        connected = [set() for _ in range(n)]
        for a, b in roads:
            connected[a].add(b)
            connected[b].add(a)
        return max(len(connected[a]) + len(connected[b]) - (b in connected[a])
                   for a in range(n) for b in range(a + 1, n))
