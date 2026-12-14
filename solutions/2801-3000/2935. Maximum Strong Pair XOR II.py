from typing import List


class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        values = sorted(set(nums))
        best = 0
        for bit in range(values[-1].bit_length() - 1, -1, -1):
            candidate = (best << 1) | 1
            largest = {}
            best <<= 1
            for y in values:
                prefix = y >> bit
                # Among earlier values with the required prefix, try the largest.
                if 2 * largest.get(prefix ^ candidate, 0) >= y:
                    best = candidate
                    break
                largest[prefix] = y
        return best
