from typing import List

class Solution:
    def minNumberOfHours(self, initialEnergy: int, initialExperience: int,
                         energy: List[int], experience: List[int]) -> int:
        hours = max(0, sum(energy) + 1 - initialEnergy)
        current = initialExperience
        for opponent in experience:
            extra = max(0, opponent + 1 - current)
            hours += extra
            current += extra + opponent
        return hours
