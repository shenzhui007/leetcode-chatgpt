from collections import deque
from typing import List


class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)
        target = n * n

        def destination(square):
            row, col = divmod(square - 1, n)
            if row % 2:
                col = n - 1 - col
            value = board[n - 1 - row][col]
            return square if value == -1 else value

        queue = deque([(1, 0)])
        seen = {1}
        while queue:
            square, moves = queue.popleft()
            if square == target:
                return moves
            for land in range(square + 1, min(target, square + 6) + 1):
                nxt = destination(land)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, moves + 1))
        return -1
