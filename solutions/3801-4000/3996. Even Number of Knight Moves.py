from typing import List


class Solution:
    def canReach(self, start: List[int], target: List[int]) -> bool:
        return sum(start)%2 == sum(target)%2
