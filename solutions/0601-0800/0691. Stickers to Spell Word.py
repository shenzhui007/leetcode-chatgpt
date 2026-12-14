from typing import List
from collections import Counter
from functools import lru_cache

class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        counts = [Counter(s) for s in stickers]
        @lru_cache(None)
        def dfs(t):
            if not t:
                return 0
            need = Counter(t)
            best = float('inf')
            for c in counts:
                if c[t[0]]:
                    rem = ''.join(sorted((need-c).elements()))
                    best = min(best, 1+dfs(rem))
            return best
        ans = dfs(''.join(sorted(target)))
        return ans if ans != float('inf') else -1
