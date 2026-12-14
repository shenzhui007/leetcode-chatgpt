from typing import List


class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        return max((a * a + b * b, a * b) for a, b in dimensions)[1]
