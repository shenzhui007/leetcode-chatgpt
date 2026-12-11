from typing import List

class Solution:
    def edgeScore(self, edges: List[int]) -> int:
        score = [0] * len(edges)
        for source, target in enumerate(edges):
            score[target] += source
        return max(range(len(edges)), key=score.__getitem__)
