from functools import lru_cache
from typing import List


class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n=len(piles)
        suffix=[0]*(n+1)
        for i in range(n-1,-1,-1):
            suffix[i]=suffix[i+1]+piles[i]

        @lru_cache(None)
        def best(i,m):
            if i+2*m>=n:
                return suffix[i]
            return suffix[i]-min(best(i+x,max(m,x)) for x in range(1,2*m+1))

        return best(0,1)
