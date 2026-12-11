from typing import List
import heapq

class Solution:
    def maxPerformance(self, n: int, speed: List[int], efficiency: List[int], k: int) -> int:
        h=[]
        total=best=0
        for e,s in sorted(zip(efficiency,speed),reverse=True):
            heapq.heappush(h,s)
            total+=s
            if len(h)>k:
                total-=heapq.heappop(h)
            best=max(best,total*e)
        return best%(10**9+7)
