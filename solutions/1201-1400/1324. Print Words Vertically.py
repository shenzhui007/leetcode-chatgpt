from itertools import zip_longest
from typing import List


class Solution:
    def printVertically(self, s: str) -> List[str]:
        return ["".join(row).rstrip() for row in zip_longest(*s.split(),fillvalue=" ")]
