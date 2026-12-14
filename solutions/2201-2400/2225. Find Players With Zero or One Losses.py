from collections import Counter
from typing import List

class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        losses = Counter()
        for winner, loser in matches:
            losses.setdefault(winner, 0)
            losses[loser] += 1

        result = [[], []]
        for player in sorted(losses):
            if losses[player] < 2:
                result[losses[player]].append(player)
        return result
