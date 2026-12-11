from typing import List
import random

class Solution:
    def __init__(self, n: int, blacklist: List[int]):
        blocked = set(blacklist)
        self.size = n-len(blocked)
        self.mapping = {}
        j=n-1
        for x in blacklist:
            if x < self.size:
                while j in blocked:
                    j-=1
                self.mapping[x]=j
                j-=1

    def pick(self) -> int:
        x=random.randrange(self.size)
        return self.mapping.get(x,x)
