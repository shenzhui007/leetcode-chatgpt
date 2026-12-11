from typing import List


class Solution:
    def updateBoard(self, board: List[List[str]], click: List[int]) -> List[List[str]]:
        row, col = click
        if board[row][col] == 'M':
            board[row][col] = 'X'
            return board

        rows, cols = len(board), len(board[0])
        stack = [(row, col)]
        board[row][col] = 'B'
        while stack:
            row, col = stack.pop()
            adjacent = [
                (r, c)
                for r in range(max(0, row - 1), min(rows, row + 2))
                for c in range(max(0, col - 1), min(cols, col + 2))
                if (r, c) != (row, col)
            ]
            mines = sum(board[r][c] in ('M', 'X') for r, c in adjacent)
            if mines:
                board[row][col] = str(mines)
                continue
            for r, c in adjacent:
                if board[r][c] == 'E':
                    board[r][c] = 'B'
                    stack.append((r, c))
        return board
