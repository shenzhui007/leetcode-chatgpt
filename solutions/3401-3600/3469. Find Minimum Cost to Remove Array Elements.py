from typing import List


class Solution:
    def minCost(self, nums: List[int]) -> int:
        dp = {nums[0]: 0}
        for i in range(1, len(nums)-1, 2):
            a, b = nums[i:i+2]
            nxt = {x: cost+max(a, b) for x, cost in dp.items()}
            for x, cost in dp.items():
                nxt[a] = min(nxt.get(a, float("inf")), cost+max(x, b))
                nxt[b] = min(nxt.get(b, float("inf")), cost+max(x, a))
            dp = nxt
        tail = nums[-1] if len(nums)%2 == 0 else 0
        return min(cost+max(x, tail) for x, cost in dp.items())
