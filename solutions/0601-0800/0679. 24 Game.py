from typing import List
from fractions import Fraction

class Solution:
    def judgePoint24(self, cards: List[int]) -> bool:
        def dfs(a):
            if len(a) == 1:
                return a[0] == 24
            for i in range(len(a)):
                for j in range(i):
                    x, y = a[i], a[j]
                    rest = [a[k] for k in range(len(a)) if k not in (i,j)]
                    vals = {x+y,x-y,y-x,x*y}
                    if x:
                        vals.add(y/x)
                    if y:
                        vals.add(x/y)
                    if any(dfs(rest+[v]) for v in vals):
                        return True
            return False
        return dfs(list(map(Fraction,cards)))
