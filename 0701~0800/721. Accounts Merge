from typing import List
from collections import defaultdict

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent, names = {}, {}
        def find(x):
            parent.setdefault(x,x)
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        for name,*emails in accounts:
            first=find(emails[0])
            for e in emails:
                names[e]=name
                parent[find(e)]=first
        groups=defaultdict(list)
        for e in names:
            groups[find(e)].append(e)
        return [[names[root]]+sorted(es) for root,es in groups.items()]
