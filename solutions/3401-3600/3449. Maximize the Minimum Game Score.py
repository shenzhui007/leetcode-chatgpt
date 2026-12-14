from typing import List


class Solution:
    def maxScore(self, points: List[int], m: int) -> int:
        def possible(goal):
            moves = carry = 0
            for i, x in enumerate(points):
                need = (goal+x-1)//x - carry
                if need <= 0 and i == len(points)-1:
                    break
                carry = max(0, need-1)
                moves += 1 + 2*carry
                if moves > m:
                    return False
            return True

        lo, hi = 0, min(points)*m
        while lo < hi:
            mid = (lo+hi+1)//2
            if possible(mid):
                lo = mid
            else:
                hi = mid-1
        return lo
