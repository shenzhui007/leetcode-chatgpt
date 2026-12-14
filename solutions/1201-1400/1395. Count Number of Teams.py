from typing import List

class Solution:
    def numTeams(self, rating: List[int]) -> int:
        ans=0
        n=len(rating)
        for j,y in enumerate(rating):
            l=sum(rating[i]<y for i in range(j))
            r=sum(rating[i]<y for i in range(j+1,n))
            ans+=l*(n-j-1-r)+(j-l)*r
        return ans
