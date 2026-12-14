from heapq import heappop, heappush
from typing import List

class Solution:
    def getNumberOfBacklogOrders(self, orders: List[List[int]]) -> int:
        buys, sells = [], []
        for price, amount, kind in orders:
            if kind == 0:
                while amount and sells and sells[0][0] <= price:
                    other, available = heappop(sells)
                    matched = min(amount, available)
                    amount -= matched
                    if available > matched:
                        heappush(sells, (other, available - matched))
                if amount:
                    heappush(buys, (-price, amount))
            else:
                while amount and buys and -buys[0][0] >= price:
                    other, available = heappop(buys)
                    matched = min(amount, available)
                    amount -= matched
                    if available > matched:
                        heappush(buys, (other, available - matched))
                if amount:
                    heappush(sells, (price, amount))
        return sum(amount for _, amount in buys + sells) % (10**9 + 7)
