from collections import Counter

class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        return sum(x%2 for x in Counter(s).values())<=k<=len(s)
