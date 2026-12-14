from collections import Counter
from typing import List


class Solution:
    def maxEqualRowsAfterFlips(self, matrix: List[List[int]]) -> int:
        patterns = Counter(tuple(bit ^ row[0] for bit in row) for row in matrix)
        return max(patterns.values())
