from typing import List

class Solution:
    def minOperationsMaxProfit(self, customers: List[int], boardingCost: int, runningCost: int) -> int:
        profit = best_profit = waiting = rotation = 0
        best_rotation = -1
        while rotation < len(customers) or waiting:
            if rotation < len(customers):
                waiting += customers[rotation]
            board = min(waiting, 4)
            waiting -= board
            profit += board * boardingCost - runningCost
            rotation += 1
            if profit > best_profit:
                best_profit = profit
                best_rotation = rotation
        return best_rotation
