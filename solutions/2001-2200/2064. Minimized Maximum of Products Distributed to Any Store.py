from typing import List

class Solution:
    def minimizedMaximum(self, n: int, quantities: List[int]) -> int:
        low, high = 1, max(quantities)
        while low < high:
            capacity = (low + high) // 2
            stores = sum((quantity + capacity - 1) // capacity for quantity in quantities)
            if stores <= n:
                high = capacity
            else:
                low = capacity + 1
        return low
