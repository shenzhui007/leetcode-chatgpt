from typing import List

class Solution:
    def threeConsecutiveOdds(self, arr: List[int]) -> bool:
        run = 0
        for value in arr:
            run = run + 1 if value % 2 else 0
            if run == 3:
                return True
        return False
