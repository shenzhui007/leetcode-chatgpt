from typing import List

class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        size = len(stoneValue)
        advantage = [0] * (size + 1)
        for i in range(size - 1, -1, -1):
            taken = 0
            best = float('-inf')
            for j in range(i, min(i + 3, size)):
                taken += stoneValue[j]
                best = max(best, taken - advantage[j + 1])
            advantage[i] = best
        if advantage[0] == 0:
            return 'Tie'
        return 'Alice' if advantage[0] > 0 else 'Bob'
