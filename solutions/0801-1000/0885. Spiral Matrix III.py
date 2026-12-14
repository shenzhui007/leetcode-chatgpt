from typing import List


class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> List[List[int]]:
        r, c = rStart, cStart
        answer = [[r, c]]
        directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        length = 1
        direction = 0
        while len(answer) < rows * cols:
            for _ in range(2):
                dr, dc = directions[direction]
                for _ in range(length):
                    r += dr
                    c += dc
                    if 0 <= r < rows and 0 <= c < cols:
                        answer.append([r, c])
                        if len(answer) == rows * cols:
                            return answer
                direction = (direction + 1) % 4
            length += 1
        return answer
