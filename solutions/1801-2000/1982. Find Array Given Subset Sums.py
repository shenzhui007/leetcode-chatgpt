from typing import List
from collections import Counter

class Solution:
    def recoverArray(self, n: int, sums: List[int]) -> List[int]:
        sums.sort()
        result = []
        for _ in range(n):
            delta = sums[1]-sums[0]
            counts = Counter(sums)
            low,high = [],[]
            for x in sums:
                if counts[x] == 0:
                    continue
                counts[x] -= 1
                counts[x+delta] -= 1
                low.append(x)
                high.append(x+delta)
            if 0 in low:
                result.append(delta)
                sums = low
            else:
                result.append(-delta)
                sums = high
        return result
