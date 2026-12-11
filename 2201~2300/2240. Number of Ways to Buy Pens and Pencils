class Solution:
    def waysToBuyPensPencils(self, total: int, cost1: int, cost2: int) -> int:
        expensive, cheap = max(cost1, cost2), min(cost1, cost2)
        return sum(remaining // cheap + 1 for remaining in range(total, -1, -expensive))
