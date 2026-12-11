from typing import List

class Solution:
    def maximumBobPoints(self, numArrows: int, aliceArrows: List[int]) -> List[int]:
        size = len(aliceArrows)
        best_score = -1
        answer = []
        for mask in range(1 << (size - 1)):
            budget = numArrows
            score = 0
            allocation = [0] * size
            for points in range(1, size):
                if mask & (1 << (points - 1)):
                    needed = aliceArrows[points] + 1
                    if needed > budget:
                        break
                    budget -= needed
                    score += points
                    allocation[points] = needed
            else:
                if score > best_score:
                    best_score = score
                    allocation[0] = budget
                    answer = allocation
        return answer
