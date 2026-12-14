from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        counts = {}
        total = 0
        for x in nums:
            nxt = {x: 1}
            for value, amount in counts.items():
                y = value & x
                nxt[y] = nxt.get(y, 0) + amount
            counts = nxt
            total += counts.get(k, 0)
        return total
