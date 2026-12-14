from typing import List

class Solution:
    def minSpeedOnTime(self, dist: List[int], hour: float) -> int:
        budget = round(hour * 100)
        if budget <= 100 * (len(dist) - 1):
            return -1

        def feasible(speed):
            whole = sum((d + speed - 1) // speed for d in dist[:-1])
            return 100 * (whole * speed + dist[-1]) <= budget * speed

        low, high = 1, 10**7
        if not feasible(high):
            return -1
        while low < high:
            middle = (low + high) // 2
            if feasible(middle):
                high = middle
            else:
                low = middle + 1
        return low
