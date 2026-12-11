from typing import List
from collections import Counter

class Solution:
    def findOriginalArray(self, changed: List[int]) -> List[int]:
        if len(changed)%2:
            return []
        counts = Counter(changed)
        if counts[0]%2:
            return []
        result = [0]*(counts[0]//2)
        for x in sorted(counts):
            if x == 0:
                continue
            count = counts[x]
            if counts[2*x] < count:
                return []
            result.extend([x]*count)
            counts[2*x] -= count
        return result
