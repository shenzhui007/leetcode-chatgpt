from typing import List

class Solution:
    def missingRolls(self, rolls: List[int], mean: int, n: int) -> List[int]:
        total = mean*(len(rolls)+n)-sum(rolls)
        if total < n or total > 6*n:
            return []
        q,r = divmod(total,n)
        return [q+1]*r+[q]*(n-r)
