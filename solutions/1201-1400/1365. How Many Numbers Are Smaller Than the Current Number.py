from typing import List

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        a=[0]*101
        for x in nums:
            a[x]+=1
        total=0
        for i,c in enumerate(a):
            a[i]=total
            total+=c
        return [a[x] for x in nums]
