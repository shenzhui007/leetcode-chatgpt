from collections import defaultdict
from typing import List

class Solution:
    def splitPainting(self, segments: List[List[int]]) -> List[List[int]]:
        changes = defaultdict(int)
        for start,end,color in segments:
            changes[start] += color
            changes[end] -= color
        answer = []
        previous = 0
        total = 0
        for point in sorted(changes):
            if total:
                answer.append([previous,point,total])
            total += changes[point]
            previous = point
        return answer
