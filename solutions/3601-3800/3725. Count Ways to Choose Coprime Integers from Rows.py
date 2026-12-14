from typing import List


class Solution:
    def countCoprime(self, mat: List[List[int]]) -> int:
        from collections import Counter
        from math import gcd
        dp = {0: 1}
        for row in mat:
            nxt = Counter()
            for x, f in Counter(row).items():
                for g, ways in dp.items():
                    nxt[gcd(x, g)] += f*ways
            dp = {g: v%1000000007 for g, v in nxt.items()}
        return dp.get(1, 0)
