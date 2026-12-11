from collections import Counter
from functools import cache
from typing import List

class Solution:
    def canDistribute(self, nums: List[int], quantity: List[int]) -> bool:
        count = len(quantity)
        capacities = sorted(Counter(nums).values(), reverse=True)[:count]
        demand = [0] * (1 << count)
        for mask in range(1, len(demand)):
            bit = mask & -mask
            demand[mask] = demand[mask ^ bit] + quantity[bit.bit_length() - 1]

        @cache
        def assign(index, pending):
            if pending == 0:
                return True
            if index == len(capacities):
                return False
            subset = pending
            while subset:
                if demand[subset] <= capacities[index] and assign(index + 1, pending ^ subset):
                    return True
                subset = (subset - 1) & pending
            return assign(index + 1, pending)

        return assign(0, len(demand) - 1)
