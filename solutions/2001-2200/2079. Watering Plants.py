from typing import List

class Solution:
    def wateringPlants(self, plants: List[int], capacity: int) -> int:
        remaining = capacity
        steps = len(plants)
        for i, required in enumerate(plants):
            if required > remaining:
                steps += 2 * i
                remaining = capacity
            remaining -= required
        return steps
