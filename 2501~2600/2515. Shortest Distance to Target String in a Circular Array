from typing import List

class Solution:
    def closestTarget(self, words: List[str], target: str, startIndex: int) -> int:
        size = len(words)
        best = size
        for i, word in enumerate(words):
            if word == target:
                distance = abs(i - startIndex)
                best = min(best, distance, size - distance)
        return best if best != size else -1
