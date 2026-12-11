from typing import List

class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        children=[[] for _ in range(n)]
        for i,p in enumerate(manager):
            if p>=0:
                children[p].append(i)
        ans=0
        stack=[(headID,0)]
        while stack:
            i,t=stack.pop()
            ans=max(ans,t)
            stack.extend((j,t+informTime[i]) for j in children[i])
        return ans
