from typing import List


class Solution:
    def reconstructMatrix(self, upper: int, lower: int, colsum: List[int]) -> List[List[int]]:
        pairs=colsum.count(2)
        if upper<pairs or lower<pairs or upper+lower!=sum(colsum):
            return []
        upper-=pairs
        a,b=[],[]
        for value in colsum:
            if value==2:
                a.append(1)
                b.append(1)
            elif value==1 and upper:
                a.append(1)
                b.append(0)
                upper-=1
            else:
                a.append(0)
                b.append(value)
        return [a,b]
