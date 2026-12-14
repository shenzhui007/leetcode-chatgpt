from typing import List


class Solution:
    def maxProfit(self, n: int, present: List[int], future: List[int], hierarchy: List[List[int]], budget: int) -> int:
        children = [[] for _ in range(n)]
        for a, b in hierarchy:
            children[a-1].append(b-1)

        def solve(u):
            dp = [[0]*(budget+1) for _ in range(2)]
            for v in children[u]:
                child = solve(v)
                for row, sub in zip(dp, child):
                    for b in range(budget, -1, -1):
                        row[b] = max(row[b-j]+sub[j] for j in range(b+1))
            ans = []
            for cost in (present[u], present[u]//2):
                row = dp[0].copy()
                for b in range(cost, budget+1):
                    row[b] = max(row[b], dp[1][b-cost]+future[u]-cost)
                ans.append(row)
            return ans

        return solve(0)[0][budget]
