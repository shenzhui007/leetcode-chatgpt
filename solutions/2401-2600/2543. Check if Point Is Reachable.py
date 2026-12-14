from math import gcd


class Solution:
    def isReachable(self, targetX: int, targetY: int) -> bool:
        # Subtraction preserves the GCD. Doubling can only add a factor of two.
        common = gcd(targetX, targetY)
        return common & (common - 1) == 0
