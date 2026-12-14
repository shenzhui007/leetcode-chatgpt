from collections import Counter
from typing import List


class Solution:
    def queryResults(self, limit: int, queries: List[List[int]]) -> List[int]:
        colors = {}
        counts = Counter()
        answer = []
        for ball, color in queries:
            if ball in colors:
                old = colors[ball]
                counts[old] -= 1
                if counts[old] == 0:
                    del counts[old]
            colors[ball] = color
            counts[color] += 1
            answer.append(len(counts))
        return answer
