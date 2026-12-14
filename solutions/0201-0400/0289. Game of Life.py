from typing import List

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = len(board)
        cols = len(board[0])

        def count_live_neighbors(row, col):
            count = 0
            for i in range(max(0, row - 1), min(rows, row + 2)):
                for j in range(max(0, col - 1), min(cols, col + 2)):
                    count += board[i][j] & 1
            count -= board[row][col] & 1
            return count

        for i in range(rows):
            for j in range(cols):
                live_neighbors = count_live_neighbors(i, j)
                if board[i][j] == 1 and (live_neighbors == 2 or live_neighbors == 3):
                    board[i][j] |= 2
                elif board[i][j] == 0 and live_neighbors == 3:
                    board[i][j] |= 2

        for i in range(rows):
            for j in range(cols):
                board[i][j] >>= 1
