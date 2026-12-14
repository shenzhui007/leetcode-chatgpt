from math import isqrt


class Solution:
    def minOperations(self, k: int) -> int:
        # Minimize value + copies subject to value * copies >= k.
        smallest_sum = isqrt(4 * k - 1) + 1
        return smallest_sum - 2
