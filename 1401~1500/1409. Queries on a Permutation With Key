from typing import List

class Solution:
    def processQueries(self, queries: List[int], m: int) -> List[int]:
        permutation = list(range(1, m + 1))
        positions = []
        for value in queries:
            index = permutation.index(value)
            positions.append(index)
            permutation.insert(0, permutation.pop(index))
        return positions
