from typing import List


class Solution:
    def maxTotalReward(self, rewardValues: List[int]) -> int:
        reachable = 1
        for x in sorted(set(rewardValues)):
            reachable |= (reachable & ((1 << x) - 1)) << x
        return reachable.bit_length() - 1
