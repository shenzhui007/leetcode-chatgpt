from typing import List

class Solution:
    def minimumRemoval(self, beans: List[int]) -> int:
        ordered = sorted(beans)
        length = len(ordered)
        retained = max(value * (length - i) for i, value in enumerate(ordered))
        return sum(ordered) - retained
