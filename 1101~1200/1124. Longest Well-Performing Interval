from typing import List


class Solution:
    def longestWPI(self, hours: List[int]) -> int:
        earliest = {}
        prefix = best = 0
        for i,h in enumerate(hours):
            prefix += 1 if h > 8 else -1
            if prefix > 0:
                best = i+1
            elif prefix-1 in earliest:
                best = max(best,i-earliest[prefix-1])
            earliest.setdefault(prefix,i)
        return best
