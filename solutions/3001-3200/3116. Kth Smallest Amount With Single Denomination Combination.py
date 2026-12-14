from collections import Counter
from itertools import combinations
from math import lcm
from typing import List


class Solution:
    def findKthSmallest(self, coins: List[int], k: int) -> int:
        divisors = []
        for coin in sorted(coins):
            if all(coin % d for d in divisors):
                divisors.append(coin)

        # Combine inclusion-exclusion terms with the same least common multiple.
        weights = Counter()
        for size in range(1, len(divisors) + 1):
            sign = 1 if size % 2 else -1
            for group in combinations(divisors, size):
                weights[lcm(*group)] += sign

        low, high = 1, k * divisors[0]
        while low < high:
            mid = (low + high) // 2
            count = sum(sign * (mid // d) for d, sign in weights.items())
            if count >= k:
                high = mid
            else:
                low = mid + 1
        return low
