from collections import Counter
from typing import List


class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        counts = Counter(arr1)
        result = []
        for value in arr2:
            result.extend([value]*counts.pop(value))
        for value in sorted(counts):
            result.extend([value]*counts[value])
        return result
