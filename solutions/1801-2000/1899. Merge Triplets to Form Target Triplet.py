from typing import List

class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        reached = [False] * 3
        for row in triplets:
            if all(a <= b for a, b in zip(row, target)):
                for i in range(3):
                    reached[i] |= row[i] == target[i]
        return all(reached)
