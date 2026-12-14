from typing import List


class Solution:
    def maximizeWin(self, prizePositions: List[int], k: int) -> int:
        # best[i] is the largest single-segment count among the first i prizes.
        best = [0]
        left = answer = 0
        for right, x in enumerate(prizePositions):
            while x - prizePositions[left] > k:
                left += 1
            size = right - left + 1
            answer = max(answer, best[left] + size)
            best.append(max(best[-1], size))
        return answer
