from typing import List


class Solution:
    def minTime(self, s: str, order: List[int], k: int) -> int:
        n = len(s)
        total = n*(n+1)//2
        if total < k:
            return -1
        span = [0]*(n+2)
        for t in reversed(range(n)):
            i = order[t]+1
            a, b = span[i-1], span[i+1]
            total -= (a+1)*(b+1)
            if total < k:
                return t
            span[i-a] = span[i+b] = a+b+1
        return 0
