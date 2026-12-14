from bisect import bisect_right
from typing import List

class Solution:
    def maximumBeauty(self, flowers: List[int], newFlowers: int, target: int,
                      full: int, partial: int) -> int:
        incomplete = sorted(value for value in flowers if value < target)
        prefix = [0]
        leveling_cost = []
        for i, value in enumerate(incomplete):
            leveling_cost.append(value * i - prefix[-1])
            prefix.append(prefix[-1] + value)

        remaining = len(incomplete)
        available = newFlowers
        best = 0
        while remaining and available >= 0:
            level_count = bisect_right(leveling_cost, available, 0, remaining)
            minimum = min(target - 1, (prefix[level_count] + available) // level_count)
            completed = len(flowers) - remaining
            best = max(best, completed * full + minimum * partial)

            remaining -= 1
            available -= target - incomplete[remaining]
        if available >= 0:
            best = max(best, len(flowers) * full)
        return best
