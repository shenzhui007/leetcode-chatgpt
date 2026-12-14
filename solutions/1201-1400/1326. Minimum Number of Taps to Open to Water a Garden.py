from typing import List


class Solution:
    def minTaps(self, n: int, ranges: List[int]) -> int:
        reach=[0]*(n+1)
        for i,radius in enumerate(ranges):
            left=max(0,i-radius)
            reach[left]=max(reach[left],min(n,i+radius))
        far=end=answer=0
        for i in range(n):
            far=max(far,reach[i])
            if i==end:
                if far<=i:
                    return -1
                answer+=1
                end=far
        return answer
