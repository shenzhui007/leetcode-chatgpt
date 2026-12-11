from typing import List

class Solution:
    def minimumMoney(self, transactions: List[List[int]]) -> int:
        total_loss = extra = 0
        for cost, cashback in transactions:
            total_loss += max(cost - cashback, 0)
            extra = max(extra, min(cost, cashback))
        return total_loss + extra
