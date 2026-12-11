from typing import List

class Solution:
    def numTimesAllBlue(self, flips: List[int]) -> int:
        hi=ans=0
        for i,x in enumerate(flips,1):
            hi=max(hi,x)
            ans+=hi==i
        return ans
