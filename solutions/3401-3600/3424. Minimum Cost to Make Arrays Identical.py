from typing import List


class Solution:
    def minCost(self, arr: List[int], brr: List[int], k: int) -> int:
        def cost(a, b):
            return sum(abs(x-y) for x, y in zip(a, b))

        return min(cost(arr, brr), k + cost(sorted(arr), sorted(brr)))
