from typing import List


class Solution:
    def minDamage(self, power: int, damage: List[int], health: List[int]) -> int:
        from fractions import Fraction
        jobs = [((h + power - 1) // power, d) for d, h in zip(damage, health)]
        jobs.sort(key=lambda pair: Fraction(*pair))
        elapsed = total = 0
        for turns, weight in jobs:
            elapsed += turns
            total += elapsed * weight
        return total
