from bisect import bisect_right
from typing import List

class Solution:
    def minWastedSpace(self, packages: List[int], boxes: List[List[int]]) -> int:
        packages = sorted(packages)
        best = float('inf')
        for supplier in boxes:
            if max(supplier) < packages[-1]:
                continue
            total = previous = 0
            for size in sorted(supplier):
                index = bisect_right(packages, size, lo=previous)
                total += size * (index - previous)
                previous = index
                if index == len(packages):
                    break
            best = min(best, total)
        if best == float('inf'):
            return -1
        return (best - sum(packages)) % (10**9 + 7)
