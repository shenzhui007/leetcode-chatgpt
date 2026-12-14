from typing import List

class Solution:
    def executeInstructions(self, n: int, startPos: List[int], s: str) -> List[int]:
        movement = {'L': (0, -1), 'R': (0, 1), 'U': (-1, 0), 'D': (1, 0)}
        result = []
        for first in range(len(s)):
            row, col = startPos
            executed = 0
            for i in range(first, len(s)):
                dr, dc = movement[s[i]]
                row += dr
                col += dc
                if not (0 <= row < n and 0 <= col < n):
                    break
                executed += 1
            result.append(executed)
        return result
