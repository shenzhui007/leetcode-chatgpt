import heapq

class StockPrice:
    def __init__(self):
        self.prices = {}
        self.latest = 0
        self.low = []
        self.high = []

    def update(self, timestamp: int, price: int) -> None:
        self.prices[timestamp] = price
        self.latest = max(self.latest,timestamp)
        heapq.heappush(self.low,(price,timestamp))
        heapq.heappush(self.high,(-price,timestamp))

    def current(self) -> int:
        return self.prices[self.latest]

    def maximum(self) -> int:
        while -self.high[0][0] != self.prices[self.high[0][1]]:
            heapq.heappop(self.high)
        return -self.high[0][0]

    def minimum(self) -> int:
        while self.low[0][0] != self.prices[self.low[0][1]]:
            heapq.heappop(self.low)
        return self.low[0][0]
