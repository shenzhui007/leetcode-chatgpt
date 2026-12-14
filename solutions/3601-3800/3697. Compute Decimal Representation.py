from typing import List


class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        return [int(c)*10**i for i, c in enumerate(str(n)[::-1]) if c != "0"][::-1]
