from typing import List

class Solution:
    def intersectionSizeTwo(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda p:(p[1],-p[0]))
        a=b=-1
        ans=0
        for l,r in intervals:
            if l>b:
                a,b=r-1,r
                ans+=2
            elif l>a:
                a,b=b,r
                ans+=1
        return ans
