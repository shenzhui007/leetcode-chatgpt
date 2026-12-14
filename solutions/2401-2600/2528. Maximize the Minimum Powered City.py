from itertools import accumulate
from typing import List

class Solution:
    def maxPower(self, stations: List[int], r: int, k: int) -> int:
        size = len(stations)
        prefix = list(accumulate(stations, initial=0))
        powers = [
            prefix[min(size, i + r + 1)] - prefix[max(0, i - r)]
            for i in range(size)
        ]

        def feasible(target):
            expires = [0] * (size + 1)
            active = 0
            remaining = k
            for i, power in enumerate(powers):
                active += expires[i]
                need = target - power - active
                if need > 0:
                    remaining -= need
                    if remaining < 0:
                        return False
                    active += need
                    expires[min(size, i + 2 * r + 1)] -= need
            return True

        low = min(powers)
        high = low + k + 1
        while high - low > 1:
            middle = (low + high) // 2
            if feasible(middle):
                low = middle
            else:
                high = middle
        return low
