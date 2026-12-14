from typing import List


class Solution:
    def countInterestingSubarrays(self, nums: List[int], modulo: int, k: int) -> int:
        counts = {0: 1}
        prefix = total = 0
        for x in nums:
            if x % modulo == k:
                prefix = (prefix + 1) % modulo
            total += counts.get((prefix - k) % modulo, 0)
            counts[prefix] = counts.get(prefix, 0) + 1
        return total
