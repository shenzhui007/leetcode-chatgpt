from typing import List

class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: List[int]) -> bool:
        for next_mass in sorted(asteroids):
            if mass < next_mass:
                return False
            mass += next_mass
        return True
