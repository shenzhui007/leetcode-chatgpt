from collections import defaultdict
from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        parent=list(range(len(s)))
        size=[1]*len(s)

        def find(i):
            while i!=parent[i]:
                parent[i]=parent[parent[i]]
                i=parent[i]
            return i

        for a,b in pairs:
            a,b=find(a),find(b)
            if a!=b:
                if size[a]<size[b]:
                    a,b=b,a
                parent[b]=a
                size[a]+=size[b]
        groups=defaultdict(list)
        for i,ch in enumerate(s):
            groups[find(i)].append(ch)
        for chars in groups.values():
            chars.sort(reverse=True)
        return "".join(groups[find(i)].pop() for i in range(len(s)))
