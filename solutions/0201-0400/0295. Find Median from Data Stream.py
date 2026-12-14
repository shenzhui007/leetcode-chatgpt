import heapq

class MedianFinder:

    def __init__(self):
        self.small_heap = [] # max heap
        self.large_heap = [] # min heap

    def addNum(self, num: int) -> None:
        if len(self.small_heap) == len(self.large_heap):
            # Insert into large heap first
            # to make sure it is at least as small as the largest in small heap
            heapq.heappush(self.large_heap, -heapq.heappushpop(self.small_heap, -num))
        else:
            # Insert into small heap first
            # to make sure it is at least as large as the smallest in large heap
            heapq.heappush(self.small_heap, -heapq.heappushpop(self.large_heap, num))

    def findMedian(self) -> float:
        if len(self.small_heap) == len(self.large_heap):
            return (-self.small_heap[0] + self.large_heap[0]) / 2
        else:
            return float(self.large_heap[0])


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
