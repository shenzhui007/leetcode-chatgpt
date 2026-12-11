from typing import List

class Solution:
    def isCovered(self, ranges: List[List[int]], left: int, right: int) -> bool:
        delta = [0] * 52
        for start, end in ranges:
            delta[start] += 1
            delta[end + 1] -= 1
        covered = 0
        for value in range(1, right + 1):
            covered += delta[value]
            if value >= left and covered == 0:
                return False
        return True
