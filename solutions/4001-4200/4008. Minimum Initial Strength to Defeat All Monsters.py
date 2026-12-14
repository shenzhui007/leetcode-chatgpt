from typing import List


class Solution:
    def minInitialStrength(self, monsters: List[int], boosts: List[List[int]]) -> int:
        delta = [0]*(len(monsters)+1)
        for l, r, v in boosts:
            delta[l] += v
            delta[r+1] -= v
        spent = bonus = ans = 0
        for i, x in enumerate(monsters):
            bonus += delta[i]
            spent += x
            if bonus < x:
                ans = max(ans, spent-bonus)
        return ans
