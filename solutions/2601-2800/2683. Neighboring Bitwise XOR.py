from typing import List


class Solution:
    def doesValidArrayExist(self, derived: List[int]) -> bool:
        parity = 0
        for bit in derived:
            parity ^= bit
        return parity == 0
