from collections import Counter
from typing import List


class Solution:
    def countBlackBlocks(self, m: int, n: int, coordinates: List[List[int]]) -> List[int]:
        blocks = Counter()
        for x, y in coordinates:
            for i in (x - 1, x):
                for j in (y - 1, y):
                    if 0 <= i < m - 1 and 0 <= j < n - 1:
                        blocks[i, j] += 1

        counts = [(m - 1) * (n - 1) - len(blocks), 0, 0, 0, 0]
        for black in blocks.values():
            counts[black] += 1
        return counts
