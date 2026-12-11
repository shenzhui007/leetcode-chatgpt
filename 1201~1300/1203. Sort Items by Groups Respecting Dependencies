from collections import deque
from typing import List


class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        group=group[:]
        for i,g in enumerate(group):
            if g==-1:
                group[i]=m
                m+=1
        items=[[] for _ in range(n)]
        groups=[[] for _ in range(m)]
        item_deg=[0]*n
        group_deg=[0]*m
        for i,dependencies in enumerate(beforeItems):
            for j in dependencies:
                items[j].append(i)
                item_deg[i]+=1
                a,b=group[j],group[i]
                if a!=b:
                    groups[a].append(b)
                    group_deg[b]+=1

        def topo(edges,degree):
            queue=deque(i for i,d in enumerate(degree) if d==0)
            order=[]
            while queue:
                node=queue.popleft()
                order.append(node)
                for nxt in edges[node]:
                    degree[nxt]-=1
                    if degree[nxt]==0:
                        queue.append(nxt)
            return order

        item_order=topo(items,item_deg)
        group_order=topo(groups,group_deg)
        if len(item_order)!=n or len(group_order)!=m:
            return []
        buckets=[[] for _ in range(m)]
        for i in item_order:
            buckets[group[i]].append(i)
        return [i for g in group_order for i in buckets[g]]
