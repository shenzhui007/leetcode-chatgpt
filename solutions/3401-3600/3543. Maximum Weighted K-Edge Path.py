from typing import List


class Solution:
    def maxWeight(self, n: int, edges: List[List[int]], k: int, t: int) -> int:
        dp = [1]*n
        mask = (1 << t)-1
        for _ in range(k):
            nxt = [0]*n
            for u, v, w in edges:
                nxt[v] |= (dp[u] << w) & mask
            dp = nxt
        return max(dp).bit_length()-1
