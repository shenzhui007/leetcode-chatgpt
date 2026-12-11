from typing import List
from collections import defaultdict

class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        first = {}
        count = defaultdict(int)
        degree, ans = 0,len(nums)
        for i,x in enumerate(nums):
            first.setdefault(x,i)
            count[x]+=1
            span=i-first[x]+1
            if count[x]>degree:
                degree,ans=count[x],span
            elif count[x]==degree:
                ans=min(ans,span)
        return ans
