from collections import Counter
from functools import cache
from itertools import combinations
from typing import List

class Solution:
    def minimumIncompatibility(self, nums: List[int], k: int) -> int:
        if max(Counter(nums).values()) > k:
            return -1

        n = len(nums)
        width = n // k
        groups = [[] for _ in nums]
        for indices in combinations(range(n), width):
            values = {nums[i] for i in indices}
            if len(values) == width:
                mask = sum(1 << i for i in indices)
                groups[indices[0]].append((mask, max(values) - min(values)))

        @cache
        def best(pending):
            if not pending:
                return 0
            first = (pending & -pending).bit_length() - 1
            return min((cost + best(pending ^ mask) for mask, cost in groups[first]
                        if pending & mask == mask), default=float('inf'))

        result = best((1 << n) - 1)
        return result if result < float('inf') else -1
