class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        from itertools import pairwise
        return all(abs(a-b) <= 2 for a, b in pairwise(map(int, s)))
