from typing import List

class Solution:
    def maxSizeSlices(self, slices: List[int]) -> int:
        k=len(slices)//3
        def solve(a):
            prev=[0]+[-float('inf')]*k
            old=prev[:]
            for x in a:
                cur=prev[:]
                for j in range(1,k+1):
                    cur[j]=max(prev[j],old[j-1]+x)
                old,prev=prev,cur
            return prev[k]
        return max(solve(slices[:-1]),solve(slices[1:]))
