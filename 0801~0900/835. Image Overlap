from collections import Counter
from typing import List


class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        a = [(r, c) for r, row in enumerate(img1) for c, v in enumerate(row) if v]
        b = [(r, c) for r, row in enumerate(img2) for c, v in enumerate(row) if v]
        shifts = Counter((x - r, y - c) for r, c in a for x, y in b)
        return max(shifts.values(), default=0)
