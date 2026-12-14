from typing import List


class Solution:
    def maximumPoints(self, enemyEnergies: List[int], currentEnergy: int) -> int:
        low = min(enemyEnergies)
        if currentEnergy < low:
            return 0
        return (currentEnergy + sum(enemyEnergies) - low) // low
