from math import gcd
from typing import List


class Solution:
    def makeSubKSumEqual(self, arr: List[int], k: int) -> int:
        step = gcd(len(arr), k)
        cost = 0
        for start in range(step):
            group = sorted(arr[start::step])
            median = group[len(group) // 2]
            cost += sum(abs(x - median) for x in group)
        return cost
