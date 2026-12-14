from typing import List


class Solution:
    def maxNumberOfAlloys(self, n: int, k: int, budget: int,
                          composition: List[List[int]], stock: List[int],
                          cost: List[int]) -> int:
        def feasible(amount):
            for recipe in composition:
                spend = 0
                for need, have, price in zip(recipe, stock, cost):
                    spend += max(0, amount * need - have) * price
                    if spend > budget:
                        break
                else:
                    return True
            return False

        low, high = 0, min(stock) + budget
        while low < high:
            mid = (low + high + 1) // 2
            if feasible(mid):
                low = mid
            else:
                high = mid - 1
        return low
