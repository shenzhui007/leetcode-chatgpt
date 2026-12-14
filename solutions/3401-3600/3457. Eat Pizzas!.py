from typing import List


class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        pizzas.sort(reverse=True)
        days = len(pizzas)//4
        odd = (days+1)//2
        return sum(pizzas[:odd]) + sum(pizzas[odd+1:odd+2*(days//2):2])
