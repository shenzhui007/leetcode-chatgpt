from typing import List


class Solution:
    def minCostToMoveChips(self, position: List[int]) -> int:
        odd=sum(value%2 for value in position)
        return min(odd,len(position)-odd)
