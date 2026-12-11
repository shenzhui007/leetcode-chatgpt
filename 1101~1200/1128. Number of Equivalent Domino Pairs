from collections import Counter
from typing import List


class Solution:
    def numEquivDominoPairs(self, dominoes: List[List[int]]) -> int:
        count = Counter()
        result = 0
        for a,b in dominoes:
            key = (min(a,b),max(a,b))
            result += count[key]
            count[key] += 1
        return result
