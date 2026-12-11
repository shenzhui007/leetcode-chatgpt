from typing import List

class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        counts = [1, 0]
        parity = total = 0
        for value in arr:
            parity ^= value & 1
            total += counts[1 - parity]
            counts[parity] += 1
        return total % (10**9 + 7)
