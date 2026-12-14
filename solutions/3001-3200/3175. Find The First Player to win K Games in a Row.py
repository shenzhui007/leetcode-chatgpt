from typing import List


class Solution:
    def findWinningPlayer(self, skills: List[int], k: int) -> int:
        leader = wins = 0
        for i in range(1, len(skills)):
            if skills[i] > skills[leader]:
                leader, wins = i, 0
            wins += 1
            if wins == k:
                break
        return leader
