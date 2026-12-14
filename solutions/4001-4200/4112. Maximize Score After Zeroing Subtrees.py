from typing import List


class Solution:
    def maxScore(self, parent: List[int], op: List[int], score: List[int]) -> int:
        children = [[] for _ in parent]
        for i in range(1, len(parent)):
            children[parent[i]].append(i)
        order = [0]
        for i in order:
            order.extend(children[i])
        dp = score.copy()
        for i in reversed(order):
            if children[i]:
                values = [dp[j] for j in children[i]]
                low = min(values)
                dp[i] += sum(values) - (low if op[i] else min(0, low))
        return dp[0]
