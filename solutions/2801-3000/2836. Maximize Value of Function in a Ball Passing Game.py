from typing import List


class Solution:
    def getMaxFunctionValue(self, receiver: List[int], k: int) -> int:
        position = list(range(len(receiver)))
        score = position.copy()
        jump = gain = receiver
        while k:
            if k & 1:
                for i, player in enumerate(position):
                    score[i] += gain[player]
                    position[i] = jump[player]
            k >>= 1
            if k:
                # Join two blocks of equal length without storing previous levels.
                gain = [points + gain[mid] for points, mid in zip(gain, jump)]
                jump = [jump[mid] for mid in jump]
        return max(score)
