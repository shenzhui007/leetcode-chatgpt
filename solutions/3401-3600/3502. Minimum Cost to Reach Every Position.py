from typing import List


class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        from itertools import accumulate
        return list(accumulate(cost, min))
