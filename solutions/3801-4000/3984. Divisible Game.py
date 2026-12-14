from typing import List


class Solution:
    def divisibleGame(self, nums: List[int]) -> int:
        best, key = -1, 2
        state = {}
        prefix = 0
        for x in nums:
            v = x
            d = 2
            while v > 1:
                if d*d > v:
                    d = v
                if v%d == 0:
                    score = x+max(0, state.get(d, 0)-prefix)
                    state[d] = score+prefix+x
                    if score > best or score == best and d < key:
                        best, key = score, d
                    while v%d == 0:
                        v //= d
                d += 1
            prefix += x
        return best*key%1000000007
