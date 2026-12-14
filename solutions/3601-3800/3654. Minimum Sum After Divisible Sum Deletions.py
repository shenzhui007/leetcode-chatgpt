from typing import List


class Solution:
    def minArraySum(self, nums: List[int], k: int) -> int:
        best = {0: 0}
        cost = 0
        quorlathin = nums
        for x in quorlathin:
            cost += x
            r = cost%k
            cost = best[r] = min(cost, best.get(r, cost))
        return cost
