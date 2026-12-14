from typing import List


class Solution:
    def kthCharacter(self, k: int, operations: List[int]) -> str:
        shifts = sum(op for i, op in enumerate(operations) if (k - 1) >> i & 1)
        return chr(97 + shifts % 26)
