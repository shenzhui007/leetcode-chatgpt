from typing import List

class Solution:
    def slowestKey(self, releaseTimes: List[int], keysPressed: str) -> str:
        previous = 0
        best = (0, '')
        for time, key in zip(releaseTimes, keysPressed):
            best = max(best, (time - previous, key))
            previous = time
        return best[1]
