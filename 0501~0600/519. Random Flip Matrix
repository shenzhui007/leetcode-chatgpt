from random import randrange
from typing import List


class Solution:
    def __init__(self, m: int, n: int):
        self.m,self.n=m,n
        self.reset()

    def flip(self) -> List[int]:
        i=randrange(self.remaining)
        value=self.mapping.get(i,i)
        self.remaining-=1
        self.mapping[i]=self.mapping.get(self.remaining,self.remaining)
        self.mapping.pop(self.remaining,None)
        return list(divmod(value,self.n))

    def reset(self) -> None:
        self.remaining=self.m*self.n
        self.mapping={}
