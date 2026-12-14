from typing import List


class Solution:
    def minMoves(self, balance: List[int]) -> int:
        if sum(balance) < 0:
            return -1
        n = len(balance)
        i = balance.index(min(balance))
        need = -balance[i]
        if need <= 0:
            return 0
        ans = 0
        for d in range(1, n//2+1):
            for j in {(i-d)%n, (i+d)%n}:
                take = min(need, balance[j])
                ans += take*d
                need -= take
                if not need:
                    return ans
        return -1
