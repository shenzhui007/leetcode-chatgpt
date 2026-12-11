from typing import List


class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        adjacent=[[] for _ in range(n)]
        for u,v in connections:
            adjacent[u].append(v)
            adjacent[v].append(u)
        discovery=[-1]*n
        low=[0]*n
        clock=0
        answer=[]
        for root in range(n):
            if discovery[root]>=0:
                continue
            discovery[root]=low[root]=clock
            clock+=1
            stack=[(root,-1,0)]
            while stack:
                node,parent,i=stack[-1]
                if i==len(adjacent[node]):
                    stack.pop()
                    if parent!=-1:
                        low[parent]=min(low[parent],low[node])
                        if low[node]>discovery[parent]:
                            answer.append([parent,node])
                    continue
                nxt=adjacent[node][i]
                stack[-1]=(node,parent,i+1)
                if nxt==parent:
                    continue
                if discovery[nxt]>=0:
                    low[node]=min(low[node],discovery[nxt])
                else:
                    discovery[nxt]=low[nxt]=clock
                    clock+=1
                    stack.append((nxt,node,0))
        return answer
