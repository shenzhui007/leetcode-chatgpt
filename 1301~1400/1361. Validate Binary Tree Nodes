from typing import List

class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: List[int], rightChild: List[int]) -> bool:
        indeg=[0]*n
        for a,b in zip(leftChild,rightChild):
            for c in (a,b):
                if c!=-1:
                    indeg[c]+=1
                    if indeg[c]>1:
                        return False
        roots=[i for i in range(n) if indeg[i]==0]
        if len(roots)!=1:
            return False
        stack=roots
        seen=set()
        while stack:
            x=stack.pop()
            if x in seen:
                return False
            seen.add(x)
            for c in (leftChild[x],rightChild[x]):
                if c!=-1:
                    stack.append(c)
        return len(seen)==n
