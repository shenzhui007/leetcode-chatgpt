from typing import List


class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones)
        reachable = 1
        for stone in stones:
            reachable |= reachable << stone
        lower = reachable & ((1 << (total//2+1))-1)
        best = lower.bit_length()-1
        return total-2*best
