from typing import List

class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        ordered = sorted(skill)
        target = ordered[0] + ordered[-1]
        chemistry = 0
        for i in range(len(ordered) // 2):
            low, high = ordered[i], ordered[-1 - i]
            if low + high != target:
                return -1
            chemistry += low * high
        return chemistry
