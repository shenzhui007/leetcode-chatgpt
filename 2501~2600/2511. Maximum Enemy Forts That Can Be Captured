from typing import List

class Solution:
    def captureForts(self, forts: List[int]) -> int:
        previous = -1
        best = 0
        for i, value in enumerate(forts):
            if value:
                if previous >= 0 and value != forts[previous]:
                    best = max(best, i - previous - 1)
                previous = i
        return best
