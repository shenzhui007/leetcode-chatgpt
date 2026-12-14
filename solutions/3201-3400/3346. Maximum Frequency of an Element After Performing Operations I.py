from typing import List


class Solution:
    def maxFrequency(self, nums: List[int], k: int, numOperations: int) -> int:
        from collections import Counter
        counts = Counter(nums)
        delta = Counter()
        for x, c in counts.items():
            delta[x-k] += c
            delta[x+k+1] -= c
            delta[x] += 0
        active = best = 0
        for x in sorted(delta):
            active += delta[x]
            best = max(best, min(active, counts[x] + numOperations))
        return best
