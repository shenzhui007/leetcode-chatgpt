from typing import List

class Solution:
    def frogPosition(self, n: int, edges: List[List[int]], t: int, target: int) -> float:
        g=[[] for _ in range(n+1)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        stack=[(1,0,t,1.0)]
        while stack:
            x,p,left,prob=stack.pop()
            children=[y for y in g[x] if y!=p]
            if x==target:
                return prob if left==0 or not children else 0.0
            if left and children:
                stack.extend((y,x,left-1,prob/len(children)) for y in children)
        return 0.0
