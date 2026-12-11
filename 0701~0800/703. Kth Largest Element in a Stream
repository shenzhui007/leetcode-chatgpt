from heapq import heappop, heappush
from typing import List

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heappush(self.heap, val)
        
        # If the size of the heap exceeds k, pop the smallest element
        if len(self.heap) > self.k:
            heappop(self.heap)
        
        # Return the kth largest element
        return self.heap[0]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
