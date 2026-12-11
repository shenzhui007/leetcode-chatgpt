from typing import List
import heapq

class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        h=[(arr[0]/arr[j],0,j) for j in range(1,len(arr))]
        heapq.heapify(h)
        for _ in range(k):
            _,i,j=heapq.heappop(h)
            if i+1<j:
                heapq.heappush(h,(arr[i+1]/arr[j],i+1,j))
        return [arr[i],arr[j]]
