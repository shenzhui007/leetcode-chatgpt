from typing import List


class Solution:
    def numMagicSquaresInside(self, grid: List[List[int]]) -> int:
        answer = 0
        for r in range(len(grid) - 2):
            for c in range(len(grid[0]) - 2):
                if grid[r + 1][c + 1] != 5:
                    continue
                square = [row[c:c + 3] for row in grid[r:r + 3]]
                if set(v for row in square for v in row) != set(range(1, 10)):
                    continue
                if (
                    all(sum(row) == 15 for row in square)
                    and all(sum(col) == 15 for col in zip(*square))
                    and sum(square[i][i] for i in range(3)) == 15
                    and sum(square[i][2 - i] for i in range(3)) == 15
                ):
                    answer += 1
        return answer
