from typing import List


class Solution:
    def minTravelTime(self, l: int, n: int, k: int, position: List[int], time: List[int]) -> int:
        from functools import cache
        from itertools import accumulate
        p = list(accumulate(time, initial=0))

        @cache
        def solve(prev, i, left):
            if i == n-1:
                return 0 if left == 0 else float("inf")
            rate = p[i+1]-p[prev+1]
            return min((position[j]-position[i])*rate + solve(i, j, left-(j-i-1))
                       for j in range(i+1, min(n, i+left+2)))

        return solve(-1, 0, k)
