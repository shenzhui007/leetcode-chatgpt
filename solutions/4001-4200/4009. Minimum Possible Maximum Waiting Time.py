from typing import List


class Solution:
    def minMaxWaitingTime(self, demand: List[int], fuel: List[int]) -> int:
        dp = {(*fuel, 0, 0): 0}
        for x in demand:
            nxt = {}
            for (a, b, u, v), w in dp.items():
                if a >= x:
                    key = (a-x, b, x, max(0, v-u))
                    nxt[key] = min(nxt.get(key, 100), max(w, u))
                if b >= x:
                    key = (a, b-x, max(0, u-v), x)
                    nxt[key] = min(nxt.get(key, 100), max(w, v))
            if not nxt:
                break
            dp = nxt
        return min(dp.values()) if sum(fuel) > sum(next(iter(dp))[:2]) else -1
