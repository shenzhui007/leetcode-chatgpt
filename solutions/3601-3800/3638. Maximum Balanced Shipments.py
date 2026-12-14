from typing import List


class Solution:
    def maxBalancedShipments(self, weight: List[int]) -> int:
        high = ans = 0
        for x in weight:
            if x < high:
                ans += 1
                high = 0
            else:
                high = x
        return ans
