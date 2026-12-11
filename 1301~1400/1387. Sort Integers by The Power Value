from functools import lru_cache

class Solution:
    def getKth(self, lo: int, hi: int, k: int) -> int:
        @lru_cache(None)
        def power(x):
            if x==1:
                return 0
            return 1+power(3*x+1 if x%2 else x//2)
        return sorted(range(lo,hi+1),key=lambda x:(power(x),x))[k-1]
