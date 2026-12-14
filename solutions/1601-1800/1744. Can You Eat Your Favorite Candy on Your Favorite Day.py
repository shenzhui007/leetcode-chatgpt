from itertools import accumulate
from typing import List

class Solution:
    def canEat(self, candiesCount: List[int], queries: List[List[int]]) -> List[bool]:
        prefix = [0] + list(accumulate(candiesCount))
        return [(day + 1) * cap > prefix[kind] and day < prefix[kind + 1]
                for kind, day, cap in queries]
