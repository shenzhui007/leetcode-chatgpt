from typing import List


class Solution:
    def maximumEnergy(self, energy: List[int], k: int) -> int:
        best = energy[-1]
        for end in range(len(energy) - k, len(energy)):
            total = 0
            for i in range(end, -1, -k):
                total += energy[i]
                best = max(best, total)
        return best
