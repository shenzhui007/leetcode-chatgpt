from typing import List

class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        low, high = 0, min(max(candies), sum(candies) // k)
        while low < high:
            portion = (low + high + 1) // 2
            if sum(pile // portion for pile in candies) >= k:
                low = portion
            else:
                high = portion - 1
        return low
