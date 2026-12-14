from collections import Counter
from math import isqrt
from typing import List


class Solution:
    def repairCars(self, ranks: List[int], cars: int) -> int:
        counts = Counter(ranks)
        lo, hi = 0, min(counts) * cars * cars
        while lo < hi:
            mid = (lo + hi) // 2
            capacity = sum(size * isqrt(mid // rank) for rank, size in counts.items())
            if capacity >= cars:
                hi = mid
            else:
                lo = mid + 1
        return lo
