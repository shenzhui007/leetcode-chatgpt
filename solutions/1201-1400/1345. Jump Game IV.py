from typing import List
from collections import defaultdict, deque

class Solution:
    def minJumps(self, arr: List[int]) -> int:
        n=len(arr)
        groups=defaultdict(list)
        for i,x in enumerate(arr):
            groups[x].append(i)
        q=deque([(0,0)])
        seen={0}
        while q:
            i,d=q.popleft()
            if i==n-1:
                return d
            for j in groups.pop(arr[i],[])+[i-1,i+1]:
                if 0<=j<n and j not in seen:
                    seen.add(j)
                    q.append((j,d+1))
