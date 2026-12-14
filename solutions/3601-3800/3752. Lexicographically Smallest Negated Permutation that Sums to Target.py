from typing import List


class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int) -> List[int]:
        total = n*(n+1)//2
        need, rem = divmod(total-target, 2)
        if rem or not 0 <= need <= total:
            return []
        neg, pos = [], []
        for x in range(n, 0, -1):
            if x <= need:
                need -= x
                neg.append(-x)
            else:
                pos.append(x)
        return neg+pos[::-1]
