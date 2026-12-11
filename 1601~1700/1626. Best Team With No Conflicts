from typing import List

class Solution:
    def bestTeamScore(self, scores: List[int], ages: List[int]) -> int:
        players = sorted(zip(scores, ages))
        best = []
        for i, (score, age) in enumerate(players):
            previous = 0
            for j in range(i):
                if players[j][1] <= age:
                    previous = max(previous, best[j])
            best.append(previous + score)
        return max(best)
