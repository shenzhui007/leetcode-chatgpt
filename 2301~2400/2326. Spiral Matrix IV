from typing import List, Optional

class Solution:
    def spiralMatrix(self, m: int, n: int, head: Optional['ListNode']) -> List[List[int]]:
        grid = [[-1] * n for _ in range(m)]
        row = col = direction = 0
        moves = ((0, 1), (1, 0), (0, -1), (-1, 0))
        while head:
            grid[row][col] = head.val
            head = head.next
            if not head:
                break
            dr, dc = moves[direction]
            r, c = row + dr, col + dc
            if not (0 <= r < m and 0 <= c < n and grid[r][c] == -1):
                direction = (direction + 1) % 4
                dr, dc = moves[direction]
            row += dr
            col += dc
        return grid
