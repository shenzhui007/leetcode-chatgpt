from bisect import bisect_right
from typing import List


class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        jobs=sorted(zip(endTime,startTime,profit))
        ends=[end for end,_,_ in jobs]
        dp=[0]*(len(jobs)+1)
        for i,(end,start,gain) in enumerate(jobs):
            j=bisect_right(ends,start,0,i)
            dp[i+1]=max(dp[i],gain+dp[j])
        return dp[-1]
