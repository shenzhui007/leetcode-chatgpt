from typing import List
from math import isqrt

class Solution:
    def closestDivisors(self, num: int) -> List[int]:
        for x in range(isqrt(num+2),0,-1):
            candidates=[[x,t//x] for t in (num+1,num+2) if t%x==0]
            if candidates:
                return min(candidates,key=lambda p:p[1]-p[0])
