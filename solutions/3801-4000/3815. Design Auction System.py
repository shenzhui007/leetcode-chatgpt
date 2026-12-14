class AuctionSystem:
    def __init__(self):
        from collections import defaultdict
        self.heaps = defaultdict(list)
        self.bids = {}

    def addBid(self, userId: int, itemId: int, bidAmount: int) -> None:
        from heapq import heappush
        self.bids[itemId, userId] = bidAmount
        heappush(self.heaps[itemId], (-bidAmount, -userId))

    def updateBid(self, userId: int, itemId: int, newAmount: int) -> None:
        self.addBid(userId, itemId, newAmount)

    def removeBid(self, userId: int, itemId: int) -> None:
        del self.bids[itemId, userId]

    def getHighestBidder(self, itemId: int) -> int:
        from heapq import heappop
        heap = self.heaps[itemId]
        while heap:
            v, u = heap[0]
            if self.bids.get((itemId, -u)) == -v:
                return -u
            heappop(heap)
        return -1
