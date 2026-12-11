from typing import List

class Solution:
    def minimumFinishTime(self, tires: List[List[int]], changeTime: int, numLaps: int) -> int:
        limit = changeTime + min(first for first, _ in tires)
        best_stint = [float('inf')] * (numLaps + 1)
        longest = 0
        for first, ratio in tires:
            if first >= limit:
                continue
            lap_time = first
            elapsed = count = 0
            while lap_time < limit and count < numLaps:
                count += 1
                elapsed += lap_time
                best_stint[count] = min(best_stint[count], elapsed)
                lap_time *= ratio
            longest = max(longest, count)

        best = [-changeTime] + [float('inf')] * numLaps
        for laps in range(1, numLaps + 1):
            best[laps] = changeTime + min(best[laps - count] + best_stint[count]
                                         for count in range(1, min(longest, laps) + 1))
        return best[numLaps]
