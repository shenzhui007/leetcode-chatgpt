from typing import List

class Solution:
    def closestCost(self, baseCosts: List[int], toppingCosts: List[int], target: int) -> int:
        toppings = {0}
        for cost in toppingCosts:
            toppings = {subtotal + count * cost for subtotal in toppings for count in range(3)}
        return min((base + topping for base in baseCosts for topping in toppings),
                   key=lambda cost: (abs(cost - target), cost))
