from collections import Counter
from typing import List


class Solution:
    def largestValsFromLabels(self, values: List[int], labels: List[int], numWanted: int, useLimit: int) -> int:
        used = Counter()
        total = 0
        for value,label in sorted(zip(values,labels),reverse=True):
            if used[label] < useLimit:
                used[label] += 1
                total += value
                numWanted -= 1
                if numWanted == 0:
                    break
        return total
