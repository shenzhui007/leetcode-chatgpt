from collections import Counter
from typing import List

class Solution:
    def mergeSimilarItems(self, items1: List[List[int]], items2: List[List[int]]) -> List[List[int]]:
        weights = Counter()
        for items in (items1, items2):
            for value, weight in items:
                weights[value] += weight
        return [[value, weights[value]] for value in sorted(weights)]
