from typing import List
import heapq

class Solution:
    def isPossible(self, target: List[int]) -> bool:
        if len(target)==1:
            return target[0]==1
        h=[-x for x in target]
        heapq.heapify(h)
        total=sum(target)
        while -h[0]>1:
            largest=-heapq.heappop(h)
            rest=total-largest
            if rest==1:
                return True
            if rest<=0 or largest<=rest or largest%rest==0:
                return False
            prev=largest%rest
            total=rest+prev
            heapq.heappush(h,-prev)
        return True
