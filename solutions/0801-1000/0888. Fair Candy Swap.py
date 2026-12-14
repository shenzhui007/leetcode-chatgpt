from typing import List


class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        difference = (sum(bobSizes) - sum(aliceSizes)) // 2
        bob = set(bobSizes)
        for a in aliceSizes:
            if a + difference in bob:
                return [a, a + difference]
        return []
