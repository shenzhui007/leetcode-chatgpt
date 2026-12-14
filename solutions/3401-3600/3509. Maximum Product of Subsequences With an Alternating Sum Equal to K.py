from typing import List


class Solution:
    def maxProduct(self, nums: List[int], k: int, limit: int) -> int:
        offset = sum(nums)
        if abs(k) > offset:
            return -1
        states = {}
        for x in nums:
            nxt = states.copy()
            key = min(x, limit+1)
            even, odd = nxt.get(key, (0, 0))
            nxt[key] = even, odd | (1 << (offset+x))
            for p, (even, odd) in states.items():
                key = min(p*x, limit+1)
                a, b = nxt.get(key, (0, 0))
                nxt[key] = a | (odd >> x), b | (even << x)
            states = nxt
        bit = 1 << (offset+k)
        return max((p for p, (a, b) in states.items() if p <= limit and (a | b) & bit), default=-1)
