from collections import Counter
from typing import List


class Solution:
    def rearrangeBarcodes(self, barcodes: List[int]) -> List[int]:
        n = len(barcodes)
        result = [0]*n
        i = 0
        for value, count in Counter(barcodes).most_common():
            for _ in range(count):
                if i >= n:
                    i = 1
                result[i] = value
                i += 2
        return result
