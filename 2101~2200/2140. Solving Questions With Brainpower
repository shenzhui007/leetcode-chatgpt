from typing import List

class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        length = len(questions)
        best = [0] * (length + 1)
        for i in range(length - 1, -1, -1):
            points, wait = questions[i]
            following = min(length, i + wait + 1)
            best[i] = max(best[i + 1], points + best[following])
        return best[0]
