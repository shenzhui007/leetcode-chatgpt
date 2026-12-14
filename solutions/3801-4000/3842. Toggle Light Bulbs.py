from typing import List


class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        from collections import Counter
        return sorted(x for x, n in Counter(bulbs).items() if n%2)
