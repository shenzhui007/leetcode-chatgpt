from typing import List


class Solution:
    def findDegrees(self, matrix: List[List[int]]) -> List[int]:
        return list(map(sum, matrix))
