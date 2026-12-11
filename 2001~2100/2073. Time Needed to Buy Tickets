from typing import List

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        target = tickets[k]
        return sum(min(amount, target if i <= k else target - 1)
                   for i, amount in enumerate(tickets))
