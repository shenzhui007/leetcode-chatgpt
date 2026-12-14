from typing import List

class Solution:
    def maxSatisfaction(self, satisfaction: List[int]) -> int:
        score = total = 0
        for value in sorted(satisfaction, reverse=True):
            total += value
            if total <= 0:
                break
            score += total
        return score
