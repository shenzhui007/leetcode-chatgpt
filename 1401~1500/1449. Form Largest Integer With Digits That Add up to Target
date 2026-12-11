from typing import List

class Solution:
    def largestNumber(self, cost: List[int], target: int) -> str:
        length = [-1] * (target + 1)
        length[0] = 0
        for total in range(1, target + 1):
            for price in cost:
                if price <= total and length[total - price] >= 0:
                    length[total] = max(length[total], 1 + length[total - price])
        if length[target] < 0:
            return '0'
        result = []
        for digit in range(9, 0, -1):
            price = cost[digit - 1]
            while target >= price and length[target - price] == length[target] - 1:
                result.append(str(digit))
                target -= price
        return ''.join(result)
