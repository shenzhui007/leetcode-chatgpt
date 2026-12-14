from typing import List

class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        baskets = sorted(position)

        def fits(gap):
            last = baskets[0]
            placed = 1
            for i in range(1, len(baskets)):
                if baskets[i] - last >= gap:
                    placed += 1
                    if placed == m:
                        return True
                    last = baskets[i]
            return False

        low, high = 1, (baskets[-1] - baskets[0]) // (m - 1)
        while low < high:
            mid = (low + high + 1) // 2
            if fits(mid):
                low = mid
            else:
                high = mid - 1
        return low
