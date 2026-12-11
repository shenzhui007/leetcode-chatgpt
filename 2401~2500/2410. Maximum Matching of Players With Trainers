from typing import List

class Solution:
    def matchPlayersAndTrainers(self, players: List[int], trainers: List[int]) -> int:
        ordered = sorted(players)
        matched = 0
        for capacity in sorted(trainers):
            if matched == len(ordered):
                break
            if ordered[matched] <= capacity:
                matched += 1
        return matched
