from bisect import bisect_left,bisect_right
from collections import defaultdict
from typing import List


class MajorityChecker:
    @staticmethod
    def merge(a,b):
        x,c=a
        y,d=b
        if x==y:
            return x,c+d
        return (x,c-d) if c>=d else (y,d-c)

    def __init__(self, arr: List[int]):
        self.positions=defaultdict(list)
        self.size=1
        while self.size<len(arr):
            self.size*=2
        self.tree=[(0,0)]*(2*self.size)
        for i,value in enumerate(arr):
            self.positions[value].append(i)
            self.tree[self.size+i]=(value,1)
        for i in range(self.size-1,0,-1):
            self.tree[i]=self.merge(self.tree[2*i],self.tree[2*i+1])

    def query(self, left: int, right: int, threshold: int) -> int:
        a,b=left+self.size,right+self.size+1
        l=r=(0,0)
        while a<b:
            if a&1:
                l=self.merge(l,self.tree[a])
                a+=1
            if b&1:
                b-=1
                r=self.merge(self.tree[b],r)
            a//=2
            b//=2
        candidate,_=self.merge(l,r)
        indices=self.positions.get(candidate,[])
        return candidate if bisect_right(indices,right)-bisect_left(indices,left)>=threshold else -1
