from typing import List


class Solution:
    def minimumLevels(self, possible: List[int]) -> int:
        total = 2 * sum(possible) - len(possible)
        score = 0
        for i in range(len(possible) - 1):
            score += 1 if possible[i] else -1
            if score > total - score:
                return i + 1
        return -1
