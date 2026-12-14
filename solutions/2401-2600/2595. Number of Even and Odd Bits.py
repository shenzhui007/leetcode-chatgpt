from typing import List


class Solution:
    def evenOddBit(self, n: int) -> List[int]:
        even = odd = 0
        while n:
            even += n & 1
            odd += (n >> 1) & 1
            n >>= 2
        return [even, odd]
