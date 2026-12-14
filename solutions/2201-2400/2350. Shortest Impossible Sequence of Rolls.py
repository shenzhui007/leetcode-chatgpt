from typing import List

class Solution:
    def shortestSequence(self, rolls: List[int], k: int) -> int:
        seen = set()
        answer = 1
        for value in rolls:
            seen.add(value)
            if len(seen) == k:
                seen.clear()
                answer += 1
        return answer
