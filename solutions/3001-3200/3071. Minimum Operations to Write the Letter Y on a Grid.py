from typing import List


class Solution:
    def minimumOperationsToWriteY(self, grid: List[List[int]]) -> int:
        n = len(grid)
        mid = n // 2
        letter, background = [0] * 3, [0] * 3
        for i, row in enumerate(grid):
            for j, value in enumerate(row):
                on_y = (j == i or j == n - 1 - i) if i < mid else j == mid
                if on_y:
                    letter[value] += 1
                else:
                    background[value] += 1
        keep = max(letter[a] + background[b] for a in range(3) for b in range(3) if a != b)
        return n * n - keep
