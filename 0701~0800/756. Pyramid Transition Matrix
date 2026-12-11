from typing import List
from functools import lru_cache
from collections import defaultdict

class Solution:
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        choices=defaultdict(list)
        for a,b,c in allowed:
            choices[a+b].append(c)
        @lru_cache(None)
        def dfs(row):
            if len(row)==1:
                return True
            def build(i,prefix):
                if i==len(row)-1:
                    return dfs(prefix)
                return any(build(i+1,prefix+c) for c in choices[row[i:i+2]])
            return build(0,'')
        return dfs(bottom)
