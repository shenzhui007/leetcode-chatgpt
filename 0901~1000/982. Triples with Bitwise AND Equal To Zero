from typing import List


class Solution:
    def countTriplets(self, nums: List[int]) -> int:
        bits = max(nums).bit_length()
        size = 1 << bits
        count = [0] * size
        for value in nums:
            count[value] += 1

        # Superset transform: count[mask] = number of values containing mask.
        for bit in range(bits):
            step = 1 << bit
            for start in range(0, size, 2 * step):
                for mask in range(start, start + step):
                    count[mask] += count[mask + step]

        # Inclusion-exclusion on bits present in the AND of all three values.
        return sum((-1 if mask.bit_count() % 2 else 1) * total**3
                   for mask, total in enumerate(count))
