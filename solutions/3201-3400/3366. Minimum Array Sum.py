from typing import List


class Solution:
    def minArraySum(self, nums: List[int], k: int, op1: int, op2: int) -> int:
        dp = {(0, 0): 0}
        for x in nums:
            h = (x+1)//2
            options = [(0, 0, x), (1, 0, h)]
            if x >= k:
                options.extend([(0, 1, x-k), (1, 1, h-k if h >= k else (x-k+1)//2)])
            nxt = {}
            for (a, b), total in dp.items():
                for i, j, y in options:
                    if a+i <= op1 and b+j <= op2:
                        key = a+i, b+j
                        nxt[key] = min(nxt.get(key, float("inf")), total+y)
            dp = nxt
        return min(dp.values())
