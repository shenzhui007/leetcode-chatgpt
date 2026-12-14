from typing import List


class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:
        r, c = next((r, c) for r in range(8) for c in range(8) if board[r][c] == "R")
        answer = 0
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = r + dr, c + dc
            while 0 <= x < 8 and 0 <= y < 8:
                if board[x][y] != ".":
                    answer += board[x][y] == "p"
                    break
                x += dr
                y += dc
        return answer
