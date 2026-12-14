from typing import List


class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        values = sorted(happiness, reverse=True)
        return sum(max(0, values[i] - i) for i in range(k))
