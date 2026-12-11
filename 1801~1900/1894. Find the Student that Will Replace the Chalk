from typing import List

class Solution:
    def chalkReplacer(self, chalk: List[int], k: int) -> int:
        k %= sum(chalk)
        for i, amount in enumerate(chalk):
            if k < amount:
                return i
            k -= amount
