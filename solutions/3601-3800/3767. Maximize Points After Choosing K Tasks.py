from typing import List


class Solution:
    def maxPoints(self, technique1: List[int], technique2: List[int], k: int) -> int:
        gain = sorted((x-y for x, y in zip(technique1, technique2)), reverse=True)
        return sum(technique2)+sum(v for i, v in enumerate(gain) if i < k or v > 0)
