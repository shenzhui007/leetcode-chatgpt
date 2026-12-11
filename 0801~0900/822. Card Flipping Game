from typing import List


class Solution:
    def flipgame(self, fronts: List[int], backs: List[int]) -> int:
        forbidden = {a for a, b in zip(fronts, backs) if a == b}
        candidates = (set(fronts) | set(backs)) - forbidden
        return min(candidates, default=0)
