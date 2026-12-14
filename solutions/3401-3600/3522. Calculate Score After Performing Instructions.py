from typing import List


class Solution:
    def calculateScore(self, instructions: List[str], values: List[int]) -> int:
        seen = set()
        i = score = 0
        while 0 <= i < len(values) and i not in seen:
            seen.add(i)
            if instructions[i] == "add":
                score += values[i]
                i += 1
            else:
                i += values[i]
        return score
