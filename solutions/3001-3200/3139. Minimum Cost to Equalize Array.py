from typing import List


class Solution:
    def minCostToEqualizeArray(self, nums: List[int], cost1: int, cost2: int) -> int:
        mod = 1_000_000_007
        n = len(nums)
        low, high, total = min(nums), max(nums), sum(nums)
        if n <= 2 or cost2 >= 2 * cost1:
            return (n * high - total) * cost1 % mod

        def cost(target):
            needed = n * target - total
            largest = target - low
            pairs = min(needed // 2, needed - largest)
            return pairs * cost2 + (needed - 2 * pairs) * cost1

        # First target where the largest deficit is at most half the total.
        balanced = max(high, (total - 2 * low + n - 3) // (n - 2))
        candidates = (high, balanced - 1, balanced, balanced + 1)
        return min(cost(t) for t in candidates if t >= high) % mod
