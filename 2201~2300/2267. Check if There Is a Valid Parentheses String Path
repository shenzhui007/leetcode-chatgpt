from typing import List

class Solution:
    def hasValidPath(self, grid: List[List[str]]) -> bool:
        rows, cols = len(grid), len(grid[0])
        if (rows + cols - 1) % 2 or grid[0][0] == ')' or grid[-1][-1] == '(':
            return False

        balances = [0] * cols
        balances[0] = 1
        for r, row in enumerate(grid):
            left = 0
            for c, char in enumerate(row):
                incoming = left | balances[c]
                current = incoming << 1 if char == '(' else incoming >> 1
                steps_left = rows + cols - 2 - r - c
                current &= (1 << (steps_left + 1)) - 1
                balances[c] = left = current
        return bool(balances[-1] & 1)
